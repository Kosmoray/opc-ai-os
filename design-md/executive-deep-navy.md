# DESIGN.md — Executive Deep-Navy (`#1B365D` Print-Grade Decision Briefing)

> **Compatible with [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md)** · Drop into any project root as `DESIGN.md` so Claude Code, Cursor, Codex, Windsurf, or v0 generates print-grade executive dashboards, B2B proposals, and analytical briefings with zero SaaS purple-gradient slop.

---

## 1. Visual Theme & Atmosphere

Calm, authoritative, institutional print clarity—inspired by sovereign wealth fund memos, *The Economist* data briefings, and senior boardroom decision decks.
- **Anti-Slop Stance**: Zero purple/cyan neon gradients, zero glassmorphism blur soup, zero decorative emoji grids (`🚀💡🔥`), zero fake SaaS chrome around static reports, and zero ungrounded decorative KPI boxes.
- **Decision Compression**: Within 10 seconds of opening on a 13" laptop or mobile chat viewer, a decision-maker sees the core verdict, the evidence table, and the exact decision required next.

---

## 2. Color Palette & Roles

Strict locked palette—no arbitrary Tailwind rainbow colors outside these semantic tokens:

| Token | Hex | Role & Usage Constraints |
| :--- | :--- | :--- |
| `--navy-primary` | `#1B365D` | Hero surface, table headers, primary section headings, key numeric anchors |
| `--navy-deep` | `#0C2236` | Deep hero gradient anchor (`135deg` into `#1B365D`) |
| `--navy-mid` | `#265592` | Interactive links, secondary diagram strokes |
| `--gold-accent` | `#AD7B27` | Restraint accent (`#E3B25A` on dark hero): section left-bars (`4px`) & callout borders (max 1–2 accents per viewport) |
| `--verdict-red` | `#D7263D` | Reserved **exclusively** for blocking risks, manual sign-off gates, or critical anomalies—never decorative |
| `--teal-pass` | `#0F766E` | Verified pass states and grounded data nodes |
| `--paper-bg` | `#F7F5F0` | Warm editorial page canvas (reduces eye glare vs. `#FFFFFF` full-bleed) |
| `--card-surface` | `#FFFFFF` | Content cards (`1px solid #E2E8F0` border, subtle `12px` radius) |
| `--table-zebra` | `#F2F6FB` | Even-row table tint for effortless horizontal row tracking |
| `--ink-primary` | `#111827` | Primary body copy (`>= 12:1` contrast on `#FFFFFF`) |
| `--ink-muted` | `#5F6B7C` | Secondary captions, units, and colophon metadata |

---

## 3. Typography Rules (Four Non-Negotiable Iron Laws)

1. **Headline-First Hierarchy — Zero `.eyebrow` Inversion (`第一行即最大直白主标题 · 严禁 .eyebrow 倒挂`)**:
   - The **very first visible text line** inside `.hero`, `section`, or `.card` MUST be its largest, plain-spoken conclusion heading (`<h1>`, `<h2>`, or `<h3>`).
   - **Strictly forbidden**: Placing `11px–13px` uppercase `.eyebrow`, `.kicker`, `.tag`, or `MODULE 01 / STEP 01` micro-labels above `<h1>/<h2>/<h3>`, or hiding the real topic in a tiny eyebrow while putting a cryptic metaphor in `<h1>`.
2. **Zero Songti Fallback (`零宋体回退`)**:
   - Editorial Sans Stack: `'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei UI', 'Microsoft YaHei', 'Noto Sans CJK SC', 'Noto Sans SC', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif`.
   - Never allow bare `serif` or Windows `SimSun` / `NSimSun` bitmap fallbacks.
3. **Tabular Monospace Numerals (`等宽数字 tabular-nums`)**:
   - Monospace Stack: `'JetBrains Mono', 'SF Mono', 'Menlo', 'Consolas', ui-monospace, monospace`.
   - Apply `font-variant-numeric: tabular-nums` to all KPI figures, currency amounts, percentages, dates, table metrics, and code pills so decimal points and columns align vertically.
4. **Zero Single-Character Orphans & Comfortable 13" Scale (`零单字成行 + 13寸舒适字阶`)**:
   - Scale floor on desktop/laptop (`1280×800` & `1440×900`): `<h1>` `28–34px` (`700`), `<h2>` `20–23px` (`700`), body paragraphs `16–17px` (`line-height: 1.72`), table cells & callouts `>= 15px`, metadata floor `>= 14px` (zero `11–12px` micro-print).
   - Wrap the final 2 CJK characters + closing punctuation of headings, paragraphs, and list items in `<span class="nb">` (`white-space: nowrap`) so a single character never dangles alone on the final line.

---

## 4. Component Stylings

- **Hero Verdict Header (`.hero`)**: Deep navy gradient (`#0C2236` → `#1B365D`), `36px 38px` padding, `14px` radius. Starts immediately with white `<h1>` (`30px+`), followed by a `16px` reader-outcome lead paragraph (`rgba(255,255,255,0.88)`). Manual `<br>` breaks inside `<h1>` must never leave trailing commas or dashes before the break.
- **Section Cards (`.card`)**: `#FFFFFF` surface, `1px solid #E2E8F0`, `26px 30px` padding, `20px` vertical rhythm. `<h2>` uses a `4px solid #AD7B27` left border with `12px` left padding.
- **Comparison Tables (`table`)**: Full width, `border-collapse: collapse`. `<th>` uses `#1B365D` background with `#FFFFFF` bold text; `tr:nth-child(even) td` uses `#F2F6FB`. **First column (`td:first-child`)** enforces `word-break: keep-all; min-width: 140px; font-weight: 600; color: #1B365D` to prevent awkward CJK label splits.
- **Evidence Callouts (`.callout`)**: Warm sand tint `#F7EFDD` with `4px solid #AD7B27` left border, `14px 18px` padding, `6px` radius.
- **KPI Strip (`.kpi-grid`, Optional)**: Include ONLY when numbers genuinely alter a decision (never pad with `3 Pillars / 1 Page` structural filler).

---

## 5. Layout Principles & Motion Whitelist

- **Container**: Centered `max-width: 1060px` single-column executive flow (`padding: 32px 18px 60px`), responsive down to `390px` mobile without horizontal scrollbar (`scrollWidth <= innerWidth`).
- **Self-Contained Single File**: Inline all CSS, SVGs, and `data:image/...;base64` images so the `.html` file forwards intact over Slack, Email, WeChat, or Feishu offline.
- **Motion Whitelist**: At most subtle scroll fade-in (`opacity` + `translateY(8px)`), card hover elevation (`-2px`), and optional KPI count-up—always paired with `@media (prefers-reduced-motion: reduce)` instant fallback.

---

## 6. Deterministic Playwright Gate

Before shipping any HTML artifact built with this `DESIGN.md`, validate geometry in headless Chromium:

```bash
python3 scripts/verify_layout_density.py path/to/output.html --min-font-px 14
```

Passing criteria: `js_errors == 0`, `overflows_primary == []`, `overflows_1280x800 == []`, `inverted_header_count == 0`, `small_text_count == 0`, and `visual_orphans_count == 0`.
