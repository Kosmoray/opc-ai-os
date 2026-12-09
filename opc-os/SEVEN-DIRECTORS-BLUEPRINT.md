# Seven-Directors OPC Operating System Blueprint (`OPC-AI-OS`)

> **Architecture Reference (`v2.0.0`) — 1 Human Founder + 7 Specialized AI Directors + 4 Decision Mother-Protocols**
> How a real One-Person Company (OPC) separates authority, context workspaces, tool permissions, and human redlines without collapsing into a noisy multi-agent chatroom.

---

## 1. Architectural Premise: Separation of Powers Over "Swarm Chat"

Most multi-agent frameworks fail in production because 10 generic personas talk to each other in a shared context window, multiplying token costs and compounding hallucination rates ($0.9^{10} = 34.8\%$).

`OPC-AI-OS` models an actual high-output boutique firm:
- **1 Human Founder** holds **direction, capital, external reputation, and 6 irreversible constitutional redlines**.
- **7 Domain AI Directors** live in **isolated workspace directories** with distinct memory ledgers, domain skills, and deterministic verifiers. They do not gossip in free-form loops; cross-functional initiatives route through a single structured bus file (`projects/<slug>/00-project-bus.md`) owned by the **Chief Strategist**.

```text
                       ┌────────────────────────────────────┐
                       │         HUMAN FOUNDER (1)          │
                       │  Vision · Taste · 6 Hard Redlines  │
                       └─────────────────┬──────────────────┘
                                         │ Default Bus & Final Drafts
                                         ▼
                       ┌────────────────────────────────────┐
                       │      2. CHIEF STRATEGIST           │
                       │  Problem Framing · Trade-offs ·    │
                       │  Cross-Role Project Bus (`00-bus`) │
                       └─────────────────┬──────────────────┘
        ┌───────────────┬────────────────┼────────────────┬───────────────┬───────────────┐
        ▼               ▼                ▼                ▼               ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   1. TECH    │ │  3. REVENUE  │ │   4. MEDIA   │ │  5. CHIEF    │ │  6. FINANCE  │ │   7. LEGAL   │
│   DIRECTOR   │ │    HUNTER    │ │   DIRECTOR   │ │   OF STAFF   │ │  & RESEARCH  │ │   COUNSEL    │
│              │ │              │ │              │ │              │ │   DIRECTOR   │ │              │
│ Agents, RAG, │ │ High-Intent  │ │ Compounding  │ │ Calendar,    │ │ 13w Cashflow,│ │ 4-Way Audit, │
│ Systems,     │ │ Signals,     │ │ Founder IP,  │ │ SOP Hygiene, │ │ Unit Econ,   │ │ Redlines,    │
│ HTML/PPT,    │ │ Paid Wedge ->│ │ Case Essays, │ │ Ops Rhythm,  │ │ Asymmetric   │ │ IP & Data    │
│ Verifiers    │ │ Turnkey Deal │ │ Distribution │ │ Health Guard │ │ Odds Sizing  │ │ Compliance   │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

---

## 2. The Seven AI Directors (Role Contracts & Boundaries)

| # | Director Role (EN / ZH) | Isolated Workspace | Core Mandate (Why This Seat Exists) | Primary Deterministic Gates |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Tech Director**<br>技术总监 | `workspaces/tech/` | Turn sold promises into working reality: production agents, guardrail RAG, web systems, print-grade HTML/decks, and internal CLI tools. | `unittest`, `verify_layout_density.py`, read-only `dayan-code-adversary` |
| **2** | **Chief Strategist**<br>首席战略官（战略总枢） | `workspaces/strategist/` | Founder's external brain and default front desk: cut through ambiguity, arbitrate trade-offs, coordinate cross-director projects, and ship client-ready prose. | `AE86-CONTEXT-GUARD`, `100X-TRINITY-PROTOCOL`, `dayan_humanize_lint.py` |
| **3** | **Revenue Hunter**<br>营收与市场总监 | `workspaces/revenue/` | Lock onto prospects closest to real cash triggers; design low-friction paid diagnostic wedges leading to turnkey deals; draft 80-word outreach battlecards. | Single-step cadence rule; verified pricing truth source (`site-facts.json`) |
| **4** | **Media Director**<br>内容与传播总监 | `workspaces/media/` | Make the founder and studio seen, remembered, and trusted by buyers via first-principles teardowns and real engineering post-mortems (one source, multi-channel). | Zero AI-slop gate (`dayan_humanize_lint.py`), reader-only clean draft rule |
| **5** | **Chief of Staff**<br>行政与运营总管 | `workspaces/ops/` | Protect founder focus, schedule, administrative continuity, meeting-to-accountability tracking, and sustainable physical health guardrails. | Explicit owner + deadline + deliverable 5-field action ledger |
| **6** | **Finance & Research Director**<br>财务与投研总监 | `workspaces/finance/` | Guard 13-week rolling cashflow survival lines, audit unit margins, and run asymmetric market/equity research (`Capital-Odds`). | Downside-first stress tests, tabular math verification, position-sizing caps |
| **7** | **Legal Counsel**<br>法务与合规总监 | `workspaces/legal/` | Catch fatal contract traps before signature: back-to-back payment clauses, uncapped liability, scope creep, IP forfeiture, and data-privacy redlines. | `dayan_contract_quickscan.py` + 4-way parallel redline replacement table |

---

## 3. The Four Decision Mother-Protocols (`四大决策母诀`)

Every non-trivial engagement routes through four composable decision protocols before touching execution skills:

### I. `Ask-Truth` (`第一诀 · 问真`) — Falsifiable Problem Framing
- **Trigger**: Ambiguous goal, messy client request, or high-cost strategic bet.
- **Discipline**: Refuse to jump straight into feature lists. Strip away assumed solutions, formulate a **falsifiable core hypothesis**, separate self-searchable facts from `<= 3` human value choices, and lock a minimal **Task Contract** (Who decides? What changes? What proves failure?).

### II. `Market-Decode` (`第二诀 · 探路`) — Industry, Product & GTM Decoding
- **Trigger**: Entering an unfamiliar vertical, pricing a B2B offer, or tearing down competitors.
- **Discipline**:
  1. **Blind Product Decode**: Map orthogonal buyer value axes and locate unoccupied ecological niches instead of copying competitor feature matrices.
  2. **Invoice-Chain Grounding**: Follow real money and regulatory sign-off chains (who holds budget vs. who blocks compliance).
  3. **High-Margin Wedge & Small-Dose EV Test**: Cut in via the highest-pain bottleneck ("salmon-roe wedge"), define explicit non-goals, and validate willingness-to-pay with minimal capital exposure.

### III. `Capital-Odds` (`第三诀 · 试金`) — Asymmetric Odds & Anti-Trap Defense
- **Trigger**: Capital allocation, secondary-market equity research, distressed asset evaluation, or R&D capex commits.
- **Discipline**:
  1. **Survival Before Upside**: Screen out value traps, balance-sheet fragility, and governance red flags first.
  2. **Moat & Payoff Calibration**: Verify true switching costs/pricing power, compute explicit upside/downside odds ratios, set liquidity-aware position limits, and write pre-committed exit triggers before entry.

### IV. `Wave-Ship` (`第四诀 · 成局`) — Topological Multi-Wave Delivery
- **Trigger**: Composite engineering, consulting, or publication builds (`Workload W >= 4`).
- **Discipline**: Build an explicit dependency DAG and execute in `4–5+` bounded waves under `AE86-CONTEXT-GUARD`:
  - `Wave 1`: Source audit, baseline lock, and trade-off alignment.
  - `Waves 2..N-1`: Deep module fabrication (`<= 2` modules per wave, zero placeholder degradation).
  - `Final Wave`: Read-only inquisitor audit (`100X-TRINITY-PROTOCOL`) + deterministic script verification + one-page archival receipt.

---

## 4. Six Constitutional Human Redlines (Founder-Only Authorization)

Autonomous execution is maximized **inside** local sandboxes (reading, researching, prototyping, running tests), because **six irreversible boundaries** always halt and require explicit Founder approval:

1. **Destructive File or Git Mutations**: Deleting user assets, batch purges, `git reset --hard`, `git push --force`, `git clean` (prefer recoverable trash/staging).
2. **External Publishing or Messaging**: Posting to public platforms, pushing public releases, or messaging anyone other than the Founder.
3. **Spending Money**: Purchasing, subscribing, calling paid external billing endpoints, or placing orders.
4. **Credentials & Identity Files**: Modifying `.env`, API keys, SSH/auth tokens, or printing any secret in plaintext.
5. **Cryptographic Assets**: Zero contact with private keys, seed phrases, keystores, signing, or transfers.
6. **Live Production Systems**: Deploying to production servers or mutating systems actively serving paying customers without an approved rollback plan.

---

## 5. Minimal Folder Skeleton to Fork Your Own OPC

```text
my-opc-os/
├── AGENTS.md                        # Root constitution + AE86 + 100x Trinity contracts
├── DESIGN.md                        # Copy from design-md/executive-deep-navy.md
├── shared-knowledge/
│   ├── brand/site-facts.json        # Single source of truth for offers, pricing & claims
│   └── wiki/cross-role-signals.md   # Shared commercial & research signal bus
├── workspaces/
│   ├── tech/AGENTS.md               # 1. Tech Director charter & memory/
│   ├── strategist/AGENTS.md         # 2. Chief Strategist charter & projects/<slug>/00-bus.md
│   ├── revenue/AGENTS.md            # 3. Revenue Hunter charter & battlecards/
│   ├── media/AGENTS.md              # 4. Media Director charter & drafts/
│   ├── ops/AGENTS.md                # 5. Chief of Staff charter & schedules/
│   ├── finance/AGENTS.md            # 6. Finance & Research Director charter & models/
│   └── legal/AGENTS.md              # 7. Legal Counsel charter & redlines/
├── skills/                          # Install from OPC-AI-OS 180 ad-free domain skills
└── scripts/                         # Deterministic stdlib calculators & Playwright layout verifier
```
