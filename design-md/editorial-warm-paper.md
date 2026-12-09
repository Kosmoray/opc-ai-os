# DESIGN.md — Editorial Warm-Paper (`#FAF6EE` *Financial Times* Flipbook & Stage Monograph)

> **Compatible with [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md)** · Drop into any project root as `DESIGN.md` to generate publication-grade `16:9` HTML flipbooks, investment monographs, keynote decks, and illustrated research essays with tactile warm-paper elegance.

---

## 1. Visual Theme & Atmosphere

Tactile, unhurried, high-craft print monograph—blending *Financial Times* warm salmon/rice-paper stock, classic letterpress ink contrast, and pen-and-ink crosshatched editorial illustrations seamlessly multiplied onto paper.
- **Dual-Mode Ergonomics**: Operates as a zero-overflow `16:9` keyboard-navigable stage flipbook (`1440×900` & `1280×800`) on desktop/laptops, and automatically unfolds into a continuous vertical editorial scroll at `<= 980px` on mobile phones.
- **Anti-Slop Stance**: Zero dark-mode cyberpunk glow, zero cookie-cutter 3-column SaaS feature cards repeated on consecutive slides, zero unframed white-box JPEG stickers floating on warm paper, and zero speaker notes leaked onto visible slides.

---

## 2. Color Palette & Roles

| Token | Hex | Role & Usage Constraints |
| :--- | :--- | :--- |
| `--paper-canvas` | `#FAF6EE` | Signature warm archival rice-paper canvas across all slides/pages |
| `--paper-panel` | `#F3EDE0` | Secondary inset cards, sidebars, and quiet comparison wells |
| `--paper-line` | `#DDD3C0` | Hairline editorial rules (`1px`) and table dividers |
| `--ink-black` | `#181614` | Warm carbon-black primary headlines and body ink |
| `--ink-secondary` | `#575047` | Supporting commentary, citations, and axis labels |
| `--ochre-gold` | `#9E6B1E` | Editorial section accents, pull-quote rules, and key highlights |
| `--cinnabar-seal` | `#C82829` | Vermilion seal accent—used sparingly (`<= 1` focal stamp or risk callout per spread) |
| `--slate-navy` | `#1B365D` | Deep analytical contrast for data tables, charts, and quantitative callouts |

---

## 3. Typography Rules (Four Non-Negotiable Iron Laws)

1. **Headline-First Hierarchy — Zero `.eyebrow` Inversion (`第一行即最大直白主标题 · 严禁 .eyebrow 倒挂`)**:
   - Every spread (`.slide`), chapter opener, and `.card` MUST open its **first visible line** with its largest, plain-spoken thesis statement (`<h1>`, `<h2>`, or `<h3>`).
   - **Strictly forbidden**: Putting `11px–14px` `.eyebrow`, `.kicker`, `CHAPTER 02`, or `PART I` micro-labels physically above the main heading. Put page numbers or section indices in a dedicated bottom folio bar, never stacked above `<h1>/<h2>`.
2. **Zero Songti Fallback (`零宋体回退`)**:
   - Clean Editorial Stack: `'PingFang SC', 'Hiragino Sans GB', 'Source Han Sans SC', 'Noto Sans CJK SC', 'Microsoft YaHei UI', 'Microsoft YaHei', -apple-system, sans-serif` (optional intentional webfont/macOS `'Songti SC'` display quotes must NEVER fall back to Windows bitmap `SimSun` / `NSimSun`; default body & headings stay clean sans-serif).
3. **Tabular Monospace Numerals (`等宽数字 tabular-nums`)**:
   - Monospace Stack: `'JetBrains Mono', 'SF Mono', ui-monospace, monospace` with `font-variant-numeric: tabular-nums` on every financial ratio, valuation multiple, year, percentage, and folio index.
4. **Zero Single-Character Orphans & Poster-Grade Scale (`零单字成行 + 13寸海报级字阶`)**:
   - 16:9 Slide Typography Floor (tested at `1280×800` 13" MacBook viewport): Cover `<h1>` `44–56px`, Slide `<h2>` `>= 36px`, Card Title `<h3>` `>= 22px`, Body Copy `18–22px` (`line-height: 1.62`), Caption Floor `>= 15px`.
   - Protect sentence endings by wrapping the final 2 CJK characters + closing punctuation in `<span class="nb">` (`white-space: nowrap`), and enforce `word-break: keep-all; min-width: 150px` on first table columns.

---

## 4. Component Stylings & Illustration Blending

- **Seamless Ink-on-Paper Illustrations**: Pen-and-ink or light watercolor illustrations on warm/white backgrounds sit inside a container with `isolation: isolate` and `img { mix-blend-mode: multiply; }`, melting ink strokes directly into `#FAF6EE` paper without rectangular bounding boxes. All images embed as `data:image/...;base64` for single-file portability.
- **Anti-Void Card Geometry**: Never place 2 lines of short text inside a `420px`-tall `1×3` vertical card column (which leaves ugly empty bottom voids). Use asymmetric `45% / 55%` editorial splits, horizontal `3-row` ledger strips, or `2×2` dense matrices so `empty_bottom_cards` gap stays `<= 120px`.
- **Rhythm Alternation**: Never repeat the exact same grid layout on two consecutive spreads; alternate between Thesis Impact Spread → Asymmetric Illustration + Argument → Quantitative Ledger Table → Contrast Matrix.
- **Physical Separation of Speaker Notes**: Visible HTML DOM contains zero presenter prompts (`Speaker note:`, `Remember to mention`, `TODO`). Keep rehearsal scripts in a separate `speaker-notes.md`.

---

## 5. Responsive Dual-Mode Layout Architecture

- **Desktop Stage (`> 980px`)**: Fixed `16:9` stage viewport (`width: 100vw; height: 100vh; overflow: hidden` per active `.slide`), supporting `ArrowLeft` / `ArrowRight` / `Space` navigation and print/PDF export.
- **Mobile Long-Scroll (`<= 980px`)**: `@media (max-width: 980px)` switches `.slide` to `display: block; height: auto; min-height: 0; padding: 36px 20px; border-bottom: 1px solid #DDD3C0` so readers in mobile chat apps scroll naturally without pinch-zooming.

---

## 6. Deterministic 100% `N/N` Playwright Gate

Every single slide (`100% N/N`, zero sampling) must pass geometric verification at both `1440×900` and `1280×800`:

```bash
python3 scripts/verify_layout_density.py path/to/flipbook.html --contact-dir /tmp/deck-sheets --max-card-empty 120 --min-font-px 15
```

Passing criteria: `overflows_primary == []`, `overflows_1280x800 == []`, `inverted_header_count == 0`, `empty_bottom_cards == []`, `small_text_count == 0`, `visual_orphans_count == 0`, plus full visual inspection of the generated `2×5` contact sheets.
