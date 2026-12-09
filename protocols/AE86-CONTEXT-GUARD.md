# AE86 Context Guard — Anti-Context-Rot & Tri-Core Calibration Contract

> **Drop-in `CLAUDE.md` / `GEMINI.md` / `AGENTS.md` Engineering Protocol (`v2.0.0`)**
> Prevents silent middle-context degradation ("brain rot") on 1M+ token frontier models, eliminates pointless clarification ping-pong, and enforces multi-wave precision delivery.

---

## Why "1M Context" Silently Ruins Production Engineering

Frontier LLMs advertise `200K–2M` token context windows, creating a dangerous trap: developers dump entire repositories, logs, and 40-turn chat histories into one thread and ask for a monolithic deliverable.

In real production workloads, **three distinct numbers must never be conflated**:
1. **Vendor Nominal Window** (`1M+` tokens — what fits without throwing an HTTP 400).
2. **Measured High-Precision Workline** (`32K–80K` tokens — where cross-file invariants, exact line numbers, and negative constraints hold zero-drop fidelity).
3. **Loss-Calibrated Business Guardrail** (the hard budget where an unspotted omission costs real money or ships broken code).

Like tuning an AE86 on a mountain pass, speed comes from **weight reduction, clean cornering lines, and knowing the exact braking point**—not overloading the chassis.

---

## 10-Second Drop-In Block (Copy into `CLAUDE.md` / `GEMINI.md` / `AGENTS.md`)

```markdown
<!-- BEGIN OPC-AI-OS: AE86-CONTEXT-GUARD -->
## AE86 Context Envelope & Anti-Rot Discipline

1. **Context Working Envelope (1M Nominal != 1M Precision)**:
   - **Comfort Input Zone**: `<= 32K tokens` (load only relevant files/slices via targeted search; never dump raw whole-repo trees).
   - **Hard Working Ceiling**: `<= 80K tokens` active context.
   - **Single-Turn Precision Output**: `<= 3,000` dense characters (or `<= 2` deeply engineered modules) per wave. Never cram 6 half-baked sections into one degraded turn.
   - **Watermark Circuit Breakers**:
     - `45%` of 80K workline -> stop loading exploratory noise; prefer subagent/script filtering.
     - `60%` of 80K workline -> compact intermediate findings into a structured state snapshot.
     - `75%` of 80K workline -> write a deterministic handoff card (goal, verified facts, touched files, next step) and switch to a fresh context.

2. **Tri-Core Calibration (Know User · Know Task · Know Model)**:
   - Classify every ambiguity before acting:
     - **Fact / Information Gap** (codebase behavior, file paths, CLI flags, public specs) -> **Research it yourself**. Never ask the human a question `grep`, `ast`, or docs can answer.
     - **Preference / Relationship / Value-Redline Trade-off** (architecture bet, destructive action, external commitments) -> If guessing wrong causes batch rework, pause once and ask **`<= 3` ultra-brief multiple-choice questions with a recommended default** on each.

3. **Workload Wave Scoring (`W = I + S + R + O`)**:
   - Score `0–2` each before coding: Local Read (`I`) + External Search (`S`) + Reasoning Depth (`R`) + Output Granularity (`O`).
   - `W <= 2`: Execute and verify in one crisp turn.
   - `W >= 4`: Split into `4–5+` explicit waves:
     - **Wave 1 (Source Lock & Calibration ONLY)**: Inventory sources, lock the canonical baseline template, and align any open trade-offs. Write zero production payload in Wave 1.
     - **Waves 2..N-1**: Build `1–2` modules per wave to production depth.
     - **Final Wave**: Run deterministic verifiers (unit tests, layout checks, clean-repo scans) and report an auditable receipt.

4. **Escalation Ladder**:
   - `Deterministic Rule / Script > Fixed Pipeline > Single Agent > Isolated Verifier > Multi-Agent`. Never spawn a multi-agent chat loop for a job 40 lines of Python stdlib can check deterministically.
<!-- END OPC-AI-OS: AE86-CONTEXT-GUARD -->
```

---

## 中文对照宪章（AE86 防静默脑腐与三核校准契约）

### 一、为什么“百万上下文”是工程质量头号隐形杀手？

必须严格区分三件事，严禁混为一谈：
1. **厂商标称窗口（1M–2M Token）**：能塞进请求体不报错的物理极限；
2. **高精实测工作线（32K 舒适区 / 80K 硬上限）**：模型在跨文件约束、负向红线与精确行号上保持零漏项的真实有效注意力区间；
3. **按错误代价设定的业务护栏**：一旦漏看一行条款或覆盖错一个字段就会赔钱、返工的安全刹车线。

当上下文越过 `80K` 后，模型并不会报错崩溃，而是发生**静默脑腐（Silent Context Rot）**：表面语气依然笃定流畅，暗地里开始丢弃早期负向约束、编造近似函数名、把精雕细琢降级为敷衍套话。

### 二、五大不会随模型换代自动消失的物理边界

| 物理边界 | 常见踩坑症状 | AE86 工程铁律 |
| :--- | :--- | :--- |
| **1. 有效注意力 $\ll$ 标称窗口** | 把几十份文档全塞进单轮，中间约束被静默遗忘 | **砍装载、投检索与渐进披露**：舒适输入 $\le 32\text{K}$，硬工作线 $\le 80\text{K}$ |
| **2. 会话内权重冻结 $\neq$ 长期记忆** | 以为多聊几轮模型就“学会了公司规矩” | **权威状态必须落盘**：关键契约写入版本化 `AGENTS.md`、Schema 与测试集 |
| **3. 语气自信 $\neq$ 事实正确** | 模型用最专业的排比句一本正经胡编引用与行号 | **生成脑 $\neq$ 审查脑**：客户无法低成本验出对错的环节，绝不裸跑全自动 |
| **4. Token 与延迟是真金白银预算** | 无熔断重试、多智能体互相寒暄烧穿配额 | **固定前缀命中缓存 + 三次失败硬熔断 + 水位达 60%/75% 主动压缩换挡** |
| **5. 多步自主链准确率复利衰减** | 10 步全自主链路单步 90% 准，跑完仅剩 $0.9^{10}=34.8\%$ | **能用确定性规则（Python 标准库）卡死的绝不交给概率提示词** |

### 三、「知人 · 知事 · 知己」动笔前校准

1. **事实缺口自己查，价值取舍给默认项**：
   - 把模糊需求先拆成四类：**信息问题、偏好问题、关系问题、价值/红线问题**。
   - **信息问题自己查**（严禁拿本地搜一下就能知道的文件路径、参数口径去反问人类）。
   - **偏好/关系/价值问题**若猜错会导致整批返工，开工前一次性抛出 **$\le 3$ 个带推荐默认项的极短选择题**，对齐后再重火力施工。
2. **按量拆波（`W = I + S + R + O`）**：
   - 本地读取 `I` + 外部查证 `S` + 推演深度 `R` + 交付颗粒度 `O`（各 `0–2` 分）：
   - `W <= 2` 轻活一轮闭环；`W >= 4` 复合工程强制拆为 `4–5` 波以上：**Wave 1 只做信源盘点、澄清确认与母本锁定**，单波高精输出控制在 `<= 3000` 有效字或 `<= 2` 个精雕模块，每波做透再进下一波。
