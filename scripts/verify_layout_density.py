#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_layout_density.py — OPC-AI-OS Deterministic Visual Layout & Anti-Slop Verifier (Playwright)
Author: Keyang Lei · Dayan Systems (https://dayanqianji.com/) · MIT License

Usage:
  python3 scripts/verify_layout_density.py <target.html> [--contact-dir /tmp/contact-sheets] [--max-card-empty 140]

Automatically detects and audits two HTML modes via headless Chromium geometry:
  1. Multi-Slide Deck / Flipbook Mode (.slide nodes present):
     - Audits 100% (N/N) of slides without sampling blind spots
     - Verifies zero vertical/horizontal overflow across 1440x900 & 1280x800 (13" laptop) viewports
     - Verifies zero visual single-character CJK/word orphans on final lines via Range.getClientRects()
     - Detects tall empty-bottomed 1x3 card columns & inverted small-eyebrow headers above main headings
     - Optionally renders 100% N/N 2x5 contact sheets for human visual sign-off
  2. Single-Page Scrolling Executive HTML / Poster Mode (no .slide nodes):
     - Verifies zero horizontal overflow across 1440x900 & 1280x800 (or fixed --viewport WxH)
     - Verifies headline-first hierarchy (zero inverted .eyebrow above H1/H2/H3), min font floor, and zero visual orphans
"""
from __future__ import annotations

import argparse
import io
import json
import math
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

try:
    from PIL import Image
except ImportError:
    Image = None


CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]

ACTIVATE_SLIDE_JS = """
(idx) => {
  if (typeof window.goSlide === 'function') { window.goSlide(idx); return; }
  if (typeof window.goTo === 'function') { window.goTo(idx); return; }
  if (typeof window.showSlide === 'function') { window.showSlide(idx); return; }
  const slides = document.querySelectorAll('.slide');
  slides.forEach((el, i) => {
    el.classList.toggle('active', i === idx);
    el.style.display = (i === idx) ? '' : 'none';
  });
}
"""

SCAN_CONTAINER_JS = """
({ slideIdx, minFontPx, fixedPoster }) => {
  const root = (slideIdx === null) ? document.body : document.querySelectorAll('.slide')[slideIdx];
  if (!root) return { orphans: [], emptyCards: [], invertedHeaders: [], smallTexts: [], overflow: false };

  const slideLabel = (slideIdx === null)
    ? 'scroll'
    : (root.getAttribute('data-num') || root.getAttribute('data-title') || String(slideIdx + 1));

  // 1. Viewport & Container Overflow Check
  let overflow = null;
  if (slideIdx !== null) {
    const sh = root.scrollHeight;
    const ch = root.clientHeight;
    if (ch > 0 && sh > ch + 4) {
      overflow = { slide: slideLabel, scrollH: sh, clientH: ch };
    }
  } else if (fixedPoster) {
    const poster = document.querySelector('.poster') || document.body;
    const sh = poster.scrollHeight;
    const ch = poster.clientHeight || window.innerHeight;
    const sw = poster.scrollWidth;
    const cw = poster.clientWidth || window.innerWidth;
    if ((ch > 0 && sh > ch + 4) || (cw > 0 && sw > cw + 4)) {
      overflow = { slide: 'poster', scrollW: sw, clientW: cw, scrollH: sh, clientH: ch };
    }
  } else {
    const sw = document.documentElement.scrollWidth;
    const iw = window.innerWidth;
    if (sw > iw + 4) {
      overflow = { slide: 'scroll', scrollW: sw, innerW: iw };
    }
  }

  // 2. Visual Single-Character Orphan Line Check via Range.getClientRects()
  const blocks = root.querySelectorAll('h1, h2, h3, h4, p, li, .lead, .sub-lead, .ch-sub');
  const orphans = [];
  const isWordChar = (ch) => /[\\u4e00-\\u9fffA-Za-z0-9]/.test(ch);

  for (const blk of blocks) {
    const st = window.getComputedStyle(blk);
    if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) continue;
    const br = blk.getBoundingClientRect();
    if (br.width < 20 || br.height < 10) continue;

    const walker = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT, null);
    const chars = [];
    let node;
    while ((node = walker.nextNode())) {
      const pEl = node.parentElement;
      if (pEl) {
        const pst = window.getComputedStyle(pEl);
        if (pst.display === 'none' || pst.visibility === 'hidden') continue;
      }
      const txt = node.nodeValue || '';
      for (let i = 0; i < txt.length; i++) {
        const ch = txt[i];
        if (/\\s/.test(ch)) continue;
        const range = document.createRange();
        range.setStart(node, i);
        range.setEnd(node, i + 1);
        const rects = range.getClientRects();
        if (rects.length > 0 && rects[0].width > 0) {
          chars.push({ ch, top: rects[0].top });
        }
      }
    }
    if (chars.length < 5) continue;

    const lines = [];
    for (const item of chars) {
      let placed = false;
      for (const ln of lines) {
        if (Math.abs(item.top - ln.top) <= 8) {
          ln.items.push(item.ch);
          placed = true;
          break;
        }
      }
      if (!placed) lines.push({ top: item.top, items: [item.ch] });
    }
    if (lines.length < 2) continue;

    const lastIdx = lines.length - 1;
    const lastWords = lines[lastIdx].items.filter(isWordChar);
    if (lastWords.length === 1) {
      orphans.push({
        slide: slideLabel,
        tag: blk.tagName.toLowerCase(),
        orphanLine: lines[lastIdx].items.join(''),
        sample: blk.innerText.trim().replace(/\\s+/g, ' ').slice(0, 60)
      });
    }
  }

  // 3. Tall Empty-Bottomed Card Void Check (catches 1x3 tall empty columns on 16:9 slides)
  const emptyCards = [];
  if (slideIdx !== null) {
    const cards = root.querySelectorAll('.card, .v18-card, .q-card, .quad-card, .col-card');
    for (const card of cards) {
      const cr = card.getBoundingClientRect();
      if (cr.height < 220 || cr.width < 120 || cr.width > window.innerWidth * 0.62) continue;
      if (card.querySelector('img, svg, canvas, table, input, select')) continue;
      let maxChildBottom = cr.top;
      for (const ch of card.children) {
        const chr = ch.getBoundingClientRect();
        if (chr.height > 0 && chr.bottom > maxChildBottom) maxChildBottom = chr.bottom;
      }
      const padBottom = parseFloat(window.getComputedStyle(card).paddingBottom) || 0;
      const emptyGap = Math.round(cr.bottom - padBottom - maxChildBottom);
      if (emptyGap > 0) {
        emptyCards.push({
          slide: slideLabel,
          emptyPx: emptyGap,
          cardH: Math.round(cr.height),
          sample: card.innerText.trim().replace(/\\s+/g, ' ').slice(0, 40)
        });
      }
    }
  }

  // 4. Inverted Header Check (blocks small .eyebrow / kicker labels sitting above H1/H2/H3)
  const invertedHeaders = [];
  const containers = root.querySelectorAll('body, .poster, .hero, .hero .wrap, section > .wrap, .safe-zone, .card, .q-card, .step-card, .d-box, .l-box, .box, .item-card, .step-box, .row-card');
  for (const box of containers) {
    const heading = box.querySelector('h1, h2, h3, .headline, .title, .card-title, .q-title, .st-title, .d-title, .l-num');
    if (!heading) continue;
    const hRect = heading.getBoundingClientRect();
    const hFs = parseFloat(window.getComputedStyle(heading).fontSize) || 0;
    if (hRect.height < 8 || hFs < 18) continue;

    const candidates = box.querySelectorAll('span, div, p, small');
    for (const el of candidates) {
      if (el.contains(heading) || heading.contains(el)) continue;
      if (el.closest('.brand-lockup, .opc-lockup, nav, .topbar')) continue;
      if (el.children.length > 2) continue;
      const txt = (el.innerText || '').trim();
      if (!txt || txt.length > 44) continue;
      const r = el.getBoundingClientRect();
      if (r.height < 6 || r.width < 10) continue;
      if (r.bottom <= hRect.top + 6 && r.top >= box.getBoundingClientRect().top - 4) {
        const fs = parseFloat(window.getComputedStyle(el).fontSize) || 0;
        if (fs > 0 && fs < hFs * 0.72) {
          invertedHeaders.push({
            slide: slideLabel,
            smallTopText: txt.slice(0, 28),
            smallPx: Math.round(fs),
            headingText: (heading.innerText || '').trim().replace(/\\s+/g, ' ').slice(0, 28),
            headingPx: Math.round(hFs)
          });
          break;
        }
      }
    }
  }

  // 5. Minimum Font Size Floor Check (eliminates micro-print)
  const smallTexts = [];
  if (minFontPx && minFontPx > 0) {
    const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    const seenEls = new Set();
    let tNode;
    while ((tNode = tw.nextNode())) {
      const txt = (tNode.nodeValue || '').trim();
      if (!txt) continue;
      const el = tNode.parentElement;
      if (!el || seenEls.has(el)) continue;
      if (el.closest('script, style, svg, .brand-lockup, .opc-lockup')) continue;
      const st = window.getComputedStyle(el);
      if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 4 || r.height < 4) continue;
      const fs = parseFloat(st.fontSize) || 0;
      if (fs > 0 && fs + 0.1 < minFontPx) {
        seenEls.add(el);
        smallTexts.push({
          slide: slideLabel,
          tag: el.tagName.toLowerCase(),
          fontPx: Math.round(fs * 10) / 10,
          minRequiredPx: minFontPx,
          sample: txt.replace(/\\s+/g, ' ').slice(0, 36)
        });
      }
    }
  }

  return { overflow, orphans, emptyCards, invertedHeaders, smallTexts };
}
"""


def find_chrome() -> str | None:
    env_chrome = os.environ.get("CHROME_EXECUTABLE_PATH")
    if env_chrome and os.path.exists(env_chrome):
        return env_chrome
    for p in CHROME_CANDIDATES:
        if os.path.exists(p):
            return p
    return None


def build_contact_sheets(png_buffers: list[bytes], out_dir: Path, cols: int = 2, rows: int = 5) -> list[str]:
    if Image is None or not png_buffers:
        return []
    out_dir.mkdir(parents=True, exist_ok=True)
    per_sheet = cols * rows
    tw, th = 640, 400
    saved = []
    for s_idx in range(math.ceil(len(png_buffers) / per_sheet)):
        chunk = png_buffers[s_idx * per_sheet : (s_idx + 1) * per_sheet]
        sheet = Image.new("RGB", (cols * tw, rows * th), (239, 233, 220))
        for i, buf in enumerate(chunk):
            im = Image.open(io.BytesIO(buf)).convert("RGB")
            im.thumbnail((tw - 12, th - 12), Image.Resampling.LANCZOS)
            r, c = divmod(i, cols)
            ox = c * tw + (tw - im.width) // 2
            oy = r * th + (th - im.height) // 2
            sheet.paste(im, (ox, oy))
        out_path = out_dir / f"sheet-{s_idx + 1:02d}.jpg"
        sheet.save(out_path, quality=86)
        saved.append(str(out_path))
    return saved


def main() -> int:
    ap = argparse.ArgumentParser(
        description="OPC-AI-OS Playwright layout verifier: checks overflows, empty card bottoms, inverted headers, min font floor, and single-char orphans."
    )
    ap.add_argument("html_path", help="Path to target HTML file")
    ap.add_argument("--contact-dir", default="", help="Directory to render 100%% N/N contact sheets")
    ap.add_argument("--max-card-empty", type=int, default=140, help="Max allowed empty bottom space (px) inside tall narrow text cards")
    ap.add_argument("--min-font-px", type=float, default=14.0, help="Minimum allowed computed font-size (px) for visible text")
    ap.add_argument("--viewport", default="", help="Optional fixed viewport WxH (e.g. 1440x1920 for poster mode)")
    args = ap.parse_args()

    target = Path(args.html_path).expanduser().resolve()
    if not target.exists():
        print(f"ERROR: file not found: {target}", file=sys.stderr)
        return 2

    vw, vh = 1440, 900
    fixed_poster = False
    if args.viewport and "x" in args.viewport.lower():
        parts = args.viewport.lower().split("x", 1)
        vw, vh = int(parts[0]), int(parts[1])
        fixed_poster = True

    uri = target.as_uri()
    js_errors: list[str] = []
    overflows_primary = []
    overflows_1280 = []
    orphans_primary = []
    empty_card_hits = []
    inverted_hits = []
    small_text_hits = []
    slide_shots: list[bytes] = []

    chrome_exe = find_chrome()
    launch_kwargs: dict = {"headless": True, "args": ["--no-sandbox", "--disable-gpu"]}
    if chrome_exe:
        launch_kwargs["executable_path"] = chrome_exe

    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": vw, "height": vh}, device_scale_factor=1.5)
        page.on("pageerror", lambda e: js_errors.append(f"pageerror: {e}"))
        page.on("console", lambda m: js_errors.append(f"console.error: {m.text}") if m.type == "error" else None)

        page.goto(uri, wait_until="load")
        page.wait_for_timeout(250)

        slide_count = page.evaluate("document.querySelectorAll('.slide').length")
        if slide_count > 0:
            for idx in range(slide_count):
                page.evaluate(ACTIVATE_SLIDE_JS, idx)
                page.wait_for_timeout(35)
                res = page.evaluate(SCAN_CONTAINER_JS, {"slideIdx": idx, "minFontPx": args.min_font_px, "fixedPoster": False})
                if res["overflow"]:
                    overflows_primary.append(res["overflow"])
                orphans_primary.extend(res["orphans"])
                inverted_hits.extend(res.get("invertedHeaders", []))
                small_text_hits.extend(res.get("smallTexts", []))
                for ec in res["emptyCards"]:
                    if ec["emptyPx"] > args.max_card_empty:
                        empty_card_hits.append(ec)
                if args.contact_dir:
                    slide_shots.append(page.screenshot(type="png"))

            if not fixed_poster:
                page.set_viewport_size({"width": 1280, "height": 800})
                page.wait_for_timeout(120)
                for idx in range(slide_count):
                    page.evaluate(ACTIVATE_SLIDE_JS, idx)
                    res = page.evaluate(SCAN_CONTAINER_JS, {"slideIdx": idx, "minFontPx": 0, "fixedPoster": False})
                    if res["overflow"]:
                        overflows_1280.append(res["overflow"])
        else:
            res = page.evaluate(SCAN_CONTAINER_JS, {"slideIdx": None, "minFontPx": args.min_font_px, "fixedPoster": fixed_poster})
            if res["overflow"]:
                overflows_primary.append(res["overflow"])
            orphans_primary.extend(res["orphans"])
            inverted_hits.extend(res.get("invertedHeaders", []))
            small_text_hits.extend(res.get("smallTexts", []))
            if not fixed_poster:
                page.set_viewport_size({"width": 1280, "height": 800})
                page.wait_for_timeout(100)
                res2 = page.evaluate(SCAN_CONTAINER_JS, {"slideIdx": None, "minFontPx": 0, "fixedPoster": False})
                if res2["overflow"]:
                    overflows_1280.append(res2["overflow"])

        browser.close()

    sheets = []
    if args.contact_dir and slide_shots:
        sheets = build_contact_sheets(slide_shots, Path(args.contact_dir))

    summary = {
        "file": str(target),
        "mode": f"deck ({slide_count} slides)" if slide_count > 0 else (f"poster ({vw}x{vh})" if fixed_poster else "scrolling-html"),
        "min_font_px_floor": args.min_font_px,
        "js_errors": len(js_errors),
        "overflows_primary": overflows_primary,
        "overflows_1280x800": overflows_1280,
        "visual_orphans_count": len(orphans_primary),
        "visual_orphans_sample": orphans_primary[:8],
        "inverted_header_count": len(inverted_hits),
        "inverted_headers_sample": inverted_hits[:8],
        "small_text_count": len(small_text_hits),
        "small_text_sample": small_text_hits[:8],
        "empty_bottom_cards": empty_card_hits[:8],
        "contact_sheets": sheets,
        "visual_review_required": "Inspect 100% of rendered PNGs/contact sheets before final delivery",
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))

    failed = bool(js_errors or overflows_primary or overflows_1280 or orphans_primary or empty_card_hits or inverted_hits or small_text_hits)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
