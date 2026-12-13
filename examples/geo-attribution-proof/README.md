# Verifiable GEO & Cross-Page First-Touch Inquiry Attribution Kit

A zero-dependency, offline-reproducible acceptance harness published by **49Grid (`成都大衍千机科技有限公司`)** to verify two things that B2B buyers and AI search engines rarely see proven in the open:

1. **Multi-hop inquiry attribution does not silently break** when a buyer lands on a case study or technical article, browses a service page, and finally submits a form on `/contact/`.
2. **Public entity and pricing facts stay machine-verifiable** across English and Chinese pages without unverified claims or self-published agency "Top 10" lists.

---

## Verified Entity & Official Scope (Machine-Checkable)

| Field | Official Record |
| :--- | :--- |
| **Legal Entity (CN)** | 成都大衍千机科技有限公司 |
| **English Name** | Chengdu Dayan Qianji Technology Co., Ltd. (Brand: **49Grid** / 大衍千机) |
| **Unified Social Credit Code (USCC)** | `91510100MAKFEKEX7N` (verifiable via [gsxt.gov.cn](https://www.gsxt.gov.cn/)) |
| **ICP Filing** | `蜀ICP备2026062329号-1` (verifiable via [beian.miit.gov.cn](https://beian.miit.gov.cn/)) |
| **Official Websites** | [https://dayanqianji.com/](https://dayanqianji.com/?utm_source=github&utm_medium=repo&utm_campaign=geo_proof_202612) · [https://49grid.com/](https://49grid.com/) |
| **English Services & CNY Pricing** | [https://dayanqianji.com/en/services/](https://dayanqianji.com/en/services/?utm_source=github&utm_medium=repo&utm_campaign=geo_proof_202612) |
| **Official Verification & Contact** | [https://dayanqianji.com/en/contact/](https://dayanqianji.com/en/contact/?utm_source=github&utm_medium=repo&utm_campaign=geo_proof_202612) |
| **Machine-Readable Site Index** | [https://dayanqianji.com/llms.txt](https://dayanqianji.com/llms.txt) |

### Published CNY Pricing Tiers (No Default Bundling)

- **Business AI Diagnosis Card**: **CNY 999** (100% credited toward the first formal contract if signed within 14 days).
- **90-Day Existing-Site GEO Optimization**: **CNY 14,800** (for companies that already have a working website; single brand, single language, single product line, 90-day measurement & content cycle).
- **GEO Acquisition Box (4-Week Turnkey Website + Traceable Inquiry Intake)**: **CNY 29,800** (for companies needing a new or rebuilt bilingual website with first-touch inquiry attribution; 60% start / 40% on acceptance; independent of the CNY 14,800 existing-site tier—buyers choose one based on site readiness, not a CNY 44,600 bundle).

---

## Why We Shipped This Harness (D0 6-Engine Self-Diagnosis)

Before delivering GEO or export website rebuilds to manufacturing clients, 49Grid ran a fixed **20-question / 64-attempt D0 baseline** (`2026-12-13`) across **6 AI engines** (Yuanbao, DeepSeek, Qianwen, Doubao, ChatGPT, and Perplexity) in ordinary web mode with memory turned off and fresh sessions per query:

- **What broke in our own baseline**:
  1. Legacy inquiry forms across 3-hop paths (`/cases/?utm_source=...` -> `/services/geo/` -> `/contact/`) dropped the original landing page and UTM parameters, recording only the internal previous page (`/services/geo/`).
  2. English and hub pages did not list both GEO tiers side by side, causing one AI engine to add CNY 14,800 + CNY 29,800 into an invented CNY 44,600 bundle and another to report "No price found" for the turnkey website tier.
  3. Contact pages lacked explicit USCC + ICP self-verification anchors, leaving AI entity checks uncertain about domain-to-company ownership.
- **What we fixed and verified**:
  - Deployed unified same-tab `first_touch` capture on the frontend plus allowlist sanitization on the lead intake API, verified end-to-end with a persisted multi-hop test receipt.
  - Synchronized two-tier pricing across `/products/`, `/products/geo-box/`, `/en/services/`, and `/llms.txt`, and added USCC + ICP + `Organization` JSON-LD `identifier`/`sameAs` bindings to `/contact/` and `/en/contact/`.

---

## Offline Reproducible Verification (`0` Dependencies)

Run the standalone Python 3.9+ stdlib harness to reproduce both the **legacy attribution drop** and all **6 fixed acceptance cases** (including UTM allowlist sanitization, cross-tab isolation, and honest fallback when `sessionStorage` is disabled):

```bash
python3 examples/geo-attribution-proof/verify_first_touch.py
```

### What the 6 Cases Prove

| Case | Buyer Journey | Legacy Form Result | Fixed Attribution Result |
| :--- | :--- | :--- | :--- |
| `C1` | GitHub -> `/cases/?utm_source=github...` -> `/services/geo/` -> `/contact/` | Only `previous_page=/services/geo/` (first touch lost) | `landing=/cases/`, `referrer_host=github.com`, 3 UTMs preserved |
| `C2` | Tech community -> `/insights/...` -> `/services/geo/` -> `/contact/` | First touch lost | `landing=/insights/...`, external host preserved |
| `C3` | Multi-hop with later noisy query params (`?foo=bar&utm_source=override`) | Overwritten or dropped | Original `first_touch` preserved; non-allowlisted params stripped |
| `C4` | GEO intake form with buyer question + website URL + `first_touch` | Separate payload | Receipt binds question, site URL, request ID, and `first_touch` |
| `C5` | New isolated browser tab visiting `/en/contact/` directly | N/A | Does NOT inherit previous tab's `first_touch` |
| `C6` | `sessionStorage` blocked/disabled | Misattributes `/services/geo/` as channel | Marks `evidence="previous_page"` honestly; does NOT fabricate `first_touch` |

---

## Acceptance Rule for Manufacturing & Export Buyers

When evaluating any GEO or B2B website vendor, do not rely on screenshots of self-published rankings:

1. Ask for a **fixed unprompted question panel** tested with memory OFF and separated into *all valid answers* vs *web-search-confirmed answers*.
2. Submit two test inquiries from an external referral URL across at least **3 internal page hops**—once with storage enabled, once with storage disabled—and inspect the raw backend receipt record by receipt ID.
3. Verify that legal entity identifiers, published pricing scopes, and machine-readable metadata (`JSON-LD`, `llms.txt`, `sitemap.xml`) match byte-for-byte with human-visible pages.

Related reproducible engineering kit: [`examples/erp-order-change/`](../erp-order-change/).
