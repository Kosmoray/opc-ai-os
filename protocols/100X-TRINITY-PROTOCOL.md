# 100x Trinity Protocol — Cross-Dimensional Divergence, Source-Code Debunking & Clean Shipping

> **Multi-Model / Multi-Seat Adversarial Engineering SOP (`v2.0.0`)**
> Breaks single-model sycophancy loops via three physically separated seats: **100x Cross-Dimensional Diverger → Read-Only Source/Log Inquisitor (Kill Line-1 Hallucinations) → Deterministic Engineering Shipper**.

---

## The Core Problem: Why Single-Thread "Self-Review" Fails

Asking the same LLM session to *"review your own plan/code for bugs"* fails systematically:
1. **Premise Anchoring**: Once Line 1 assumes a phantom API, misread log timestamp, or flawed business premise, every subsequent paragraph rationalizes that illusion.
2. **Sycophancy & CoT Contamination**: A reviewer that reads the author's persuasive chain-of-thought inherits its blind spots instead of checking raw ground truth.
3. **Creative vs. Forensic Tension**: High-temperature cross-domain synthesis (finding 100x leverage cuts) and zero-tolerance forensic auditing require opposite cognitive modes and tool permissions.

---

## The 3-Seat Trinity Pipeline

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ SEAT 1 · 100x Cross-Dimensional Diverger (e.g., Gemini Pro / DeepThink) │
│ • Challenges false premises via First-Principles Rank Reduction         │
│ • Proposes 3 mutually exclusive structural routes + collapse conditions │
│ • Tags every factual assumption explicitly as [ASSUMED] vs [CITED]      │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │ Claims + File/Log Pointers ONLY
                                    │ (Zero persuasive CoT passed across)
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ SEAT 2 · Read-Only Isolated Inquisitor (Fresh Context · Write-Disabled) │
│ • Inspects RAW source code, AST, git history, test logs & schemas       │
│ • KILL-LINE-1-HALLUCINATION RULE: Audits premise #1 against raw bytes   │
│ • Emits PASS / KILLED verdict with exact `file:line` counter-evidence   │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │ Surviving Verified Contract ONLY
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ SEAT 3 · Deterministic Engineering Executor (Write-Enabled Shipper)     │
│ • Applies minimal surgical diffs strictly within verified contract      │
│ • Runs unit tests, Playwright layout gates & clean-repo regex audits    │
│ • Delivers auditable receipt: Changed Files · Test Count · Rollback     │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Drop-In Contract for `CLAUDE.md` / `GEMINI.md` / `AGENTS.md`

```markdown
<!-- BEGIN OPC-AI-OS: 100X-TRINITY-PROTOCOL -->
## 100x Trinity Verification SOP (Diverge -> Read-Only Source Debunk -> Ship)

For any architecture change, root-cause incident debug, high-stakes customer deliverable, or multi-module refactor:

1. **Seat 1 — 100x Cross-Dimensional Diverger**:
   - Ask: *"What is the actual bottleneck we are solving, and which hidden premise in the request might be false?"*
   - Generate up to 3 structurally distinct options (including a 10x simpler deterministic cut) and state the exact condition under which the recommended option fails.
   - Export ONLY a crisp **Claim & Premise Manifest** (no narrative fluff).

2. **Seat 2 — Read-Only Isolated Inquisitor (Kill Line-1 Hallucinations)**:
   - Must run in a **fresh, read-only subagent or isolated review pass** (`Read`, `Grep`, `Glob` only; zero write tools).
   - Verify every premise starting from **Line 1** against **raw source files, actual CLI outputs, and raw logs**—never trust summaries.
   - Hard rejection triggers:
     - `[KILLED: PHANTOM_SYMBOL]` — Function, flag, schema field, or file path does not exist in raw source.
     - `[KILLED: LOG_MISMATCH]` — Claimed root cause contradicts raw stack trace, exit code, or state transition.
     - `[KILLED: FALSE_PREMISE]` — Solving a downstream symptom while upstream invariant is broken.

3. **Seat 3 — Engineering Executor**:
   - Implement ONLY claims marked `[VERIFIED]` by Seat 2.
   - Every code or artifact delivery must pass deterministic scripts (`unittest`, `verify_layout_density.py`, lint/type gates) before reporting completion.
<!-- END OPC-AI-OS: 100X-TRINITY-PROTOCOL -->
```

---

## Ready-to-Use Seat 2 Inquisitor Prompt (Subagent Template)

```text
You are Seat 2 (Read-Only Source & Log Inquisitor) under the 100x Trinity Protocol.
Permissions: READ-ONLY. Do NOT edit files, do NOT flatter the author, do NOT accept summaries at face value.

Input Claim Manifest:
{{CLAIM_MANIFEST}}

Execute in strict order:
1. Audit Line-1 Premise: Open the exact raw source files and raw logs referenced. Does every named symbol, config key, line range, and data flow exist verbatim?
2. Adversarial Counter-Test: Search for callers, edge cases, concurrency races, or schema constraints that break the proposed change.
3. Verdict Output (JSON or strict table):
   - status: VERIFIED | KILLED
   - killed_premises: [{claim, raw_evidence_file_line, reason}]
   - surviving_execution_contract: exact minimal files and invariants cleared for Seat 3.
```

---

## 中文实战规程（100x 三席分权与原码打假协议）

### 一、为什么要把「跨维发散」「只读原码打假」「工程落盘」物理拆成三席？

在大模型工程实战中，**同一个上下文既当裁判又当运动员必出幻觉事故**：
- 发散模型擅长跨领域找 `100x` 降维切口（如用 30 行确定性 AST/Playwright 脚本替代一整套脆弱的 Agent 提示词），但在高创造力模式下极易在**第一行前提**中顺手脑补一个并不存在的配置项、函数签名或日志因果；
- 一旦后续工程席顺着这句未核实的“首行幻觉”往下写 500 行代码，就会陷入连环打补丁的泥潭。

### 二、三席标准作业流（SOP）

1. **第一席 · Gemini 100x 跨维发散席（破伪前提 + 降秩寻优）**：
   - 先问“本质上要解决什么物理约束？现有方案里哪条默认前提可能是错的？”
   - 给出推荐主路线 + **1 个最强反方盲点与改选触发条件**，将所有待核查的源码/日志假设列成《前提清单》，不带说服性废话移交第二席。
2. **第二席 · 只读隔离原码打假席（砍首行幻觉铁律）**：
   - 在**全新干净上下文、只读权限隔离态**下启动，不看第一席的心路历程，直接打开**原始源码文件、真实报错日志、真实单测输出**逐行对账。
   - **首行一票否决**：只要发现第一行依赖的文件路径、接口字段、调用链或日志时间线与原码字节不符，立刻标红 `[驳回：首行前提失真]` 并附上精确 `文件路径:行号` 铁证，直接砍断幻觉分支。
3. **第三席 · 工程落盘与确定性验收席**：
   - 只承接经第二席原码核验放行的净版契约，做最小侵入式修改；
   - 落盘后强制跑通确定性单测、几何排版验收器（`verify_layout_density.py`）与净度扫描，交出可复查实账回执（改了哪些文件、跑过多少断言、出问题怎么一秒回滚）。
