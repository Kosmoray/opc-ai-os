# OPC-AI-OS 中文完整文档 (`v2.0.0`)

**OPC-AI-OS：来自真实「1 人创始人 + 7 位 AI 总监」工作室的防脑腐工程协议、Playwright 几何级零塑料味排版验收器、双出版级 `DESIGN.md` 视觉系统、16 把零依赖 Python 离线精算器与 180 枚零广告净版实战技能。**

<p>
  <a href="https://github.com/Kosmoray/opc-ai-os/releases"><img src="https://img.shields.io/badge/版本-v2.0.0-1B365D?style=flat-square" alt="v2.0.0"/></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/开源协议-MIT-0F766E?style=flat-square" alt="MIT License"/></a>
  <a href="./SANITIZATION.md"><img src="https://img.shields.io/badge/提示词广告-0%25_纯净方法论-AD7B27?style=flat-square" alt="Zero Prompt Ads"/></a>
  <a href="./scripts/"><img src="https://img.shields.io/badge/Python_精算器-16_把纯标准库零依赖-3776AB?style=flat-square" alt="16 Zero-Dep Python Tools"/></a>
  <a href="./README.md"><strong>🇬🇧 English Flagship README</strong></a>
</p>

![Zero-Slop Visual Diff](./assets/zero-slop-diff.gif)

---

## ⚡ 10 秒极速上手

无需 API Key、无需注册账号、100% 剃光提示词硬广与外链干扰，按需取用任意一层：

```bash
git clone https://github.com/Kosmoray/opc-ai-os.git && cd opc-ai-os

# 1. 给 Claude Code / Gemini / Codex / Cursor 装上「防百万上下文静默脑腐」契约
cat protocols/AE86-CONTEXT-GUARD.md >> /path/to/your-project/CLAUDE.md

# 2. 一键把 Markdown 编译为「第一行即 H1 大标题」的 #1B365D 深海蓝单文件 HTML，并用 Playwright 验收几何排版
python3 scripts/dayan_html_compiler.py examples/sample_ai_slop.md /tmp/brief.html
python3 scripts/verify_layout_density.py /tmp/brief.html

# 3. 离线直跑 16 把纯标准库 Python 精算与排雷工具（零 pip 依赖，毫秒级响应）
python3 scripts/dayan_contract_quickscan.py examples/sample_b2b_contract.md
python3 scripts/industry/liquid_cooling_uqd_calc.py --demo
python3 scripts/industry/semi_fab_coa_yield_calc.py --demo

# 4. 一键安装全部 180 枚净版 SKILL.md（或按需只装单枚）
npx -y skills add Kosmoray/opc-ai-os
npx -y skills add Kosmoray/opc-ai-os --skill dayan-humanize-pro
```

---

## 🛡️ 首屏三大真核武（先立工程铁律，再装 180 枚技能）

### 核武 1 · 防静默脑腐与 100x 原码打假协议（[`protocols/`](./protocols/)）
- **[`protocols/AE86-CONTEXT-GUARD.md`](./protocols/AE86-CONTEXT-GUARD.md)** —— 即插即用 `CLAUDE.md` / `GEMINI.md` / `AGENTS.md` 契约：
  - **锁死 `32K` 舒适输入区 / `80K` 硬工作线**：打破“1M 标称窗口 = 单轮无限精度”幻觉，内置 `45% / 60% / 75%` 水位压缩换挡熔断；
  - **知人 · 知事 · 知己**：**事实缺口自己查**（绝不拿 `grep` 能查到的路径参数去反问人），只有猜错会导致整批返工的**偏好/关系/价值红线取舍**才一次性抛出 `<= 3` 个带推荐默认项的短选择题；
  - **`W = I + S + R + O` 分波引擎**：`W >= 4` 复合任务强制拆为 `4–5+` 波，`Wave 1` 只锁信源与母本，单波高精输出 `<= 3000` 字或 `<= 2` 个精雕模块。
- **[`protocols/100X-TRINITY-PROTOCOL.md`](./protocols/100X-TRINITY-PROTOCOL.md)** —— 三席物理分权 SOP：
  - **第一席（Gemini 100x 跨维发散席）** 破伪前提找降秩切口 → **第二席（只读隔离原码打假席）** 直接核对原始源码与日志字节、**一票砍断首行幻觉** → **第三席（工程落盘席）** 最小改动落盘并跑确定性单测验收。

### 核武 2 · Playwright 几何级防 AI 塑料味排版验收器 + 双出版级 `DESIGN.md`（[`design-md/`](./design-md/)）
- **[`scripts/verify_layout_density.py`](./scripts/verify_layout_density.py)** —— 基于无头 Chromium 真实渲染几何坐标的确定性门禁，100% 全量遍历（`N/N` 零抽样漏检）`1440×900` 与 `1280×800`（13 寸笔记本）双视口：
  - 自动拦截 **首行小字眉标倒挂**（严禁 `.eyebrow` / `MODULE 01` 压在 `H1/H2/H3` 头顶）；
  - 通过 `Range.getClientRects()` 逐字坐标揪出 **视觉末行单字成行（孤字落尾）**；
  - 自动拦截 **13 寸屏横纵向溢出**、**16:9 并列窄卡底部大块空洞** 与 **低于 `14px` 蚂蚁小字**。
- **两套兼容 [`VoltAgent/awesome-design-md`](https://github.com/VoltAgent/awesome-design-md) 标准的出版级视觉规范**（复制为项目根目录 `DESIGN.md` 即刻生效）：
  - **[`design-md/executive-deep-navy.md`](./design-md/executive-deep-navy.md)** —— `#1B365D` 深海蓝政商印刷看板规范（第一行即最大直白主标题、零宋体回退、等宽数字 `tabular-nums`、零单字成行）。
  - **[`design-md/editorial-warm-paper.md`](./design-md/editorial-warm-paper.md)** —— `#FAF6EE` 金融时报级暖宣纸 16:9 画册规范（钢笔淡彩 `mix-blend-mode: multiply` 无框融纸、桌面翻页 + 手机自动长卷双模）。

### 核武 3 · 一人公司 + 7 位 AI 总监分权 OS 架构图谱（[`opc-os/SEVEN-DIRECTORS-BLUEPRINT.md`](./opc-os/SEVEN-DIRECTORS-BLUEPRINT.md)）
- 完整公开 **1 位人类创始人 + 7 位独立工作区 AI 总监**（`Tech Director` 技术总监、`Chief Strategist` 首席战略官、`Revenue Hunter` 营收总监、`Media Director` 内容传播总监、`Chief of Staff` 行政运营总管、`Finance & Research Director` 财务与投研总监、`Legal Counsel` 法务总监）的职责边界、跨岗单文件项目总线（`00-project-bus.md`）、四大决策母诀（**`Ask-Truth` 问真 / `Market-Decode` 探路 / `Capital-Odds` 试金 / `Wave-Ship` 成局**）与 6 条人类专属拍板红线。

---

## 🧮 16 把零依赖 Python 标准库精算与排雷器（`scripts/`）

[离线复算这笔阀门报价](./examples/valve-quote/)，看同一笔调机费怎样影响 15 件的订单。也可以[直接在线试算](https://dayanqianji.com/products/quote-guard/?utm_source=github&utm_medium=repo&utm_campaign=quote#sim-s02)。

- [`examples/three-way-reconciliation`](./examples/three-way-reconciliation/) — B2B 销售三单自动核销算例（订单 × 发货 × 银行回款：合并打款、手续费单列、同额跨户拦截、多组合歧义强制转人工、流水号幂等防重）。维护方：**成都大衍千机科技有限公司（大衍千机 / 49Grid）** · [三单核销盒在线试算](https://dayanqianji.com/products/recon-box/?utm_source=github&utm_medium=repo&utm_campaign=recon)
- [`examples/b2b-site-ai-crawl-audit`](./examples/b2b-site-ai-crawl-audit/) — 工业官网与外贸独立站 AI 正文提取串词及 RFQ 询价 6 项必填字段静态自检算例。维护方：**成都大衍千机科技有限公司（大衍千机 / 49Grid）** · [外贸独立站](https://dayanqianji.com/export-site/?utm_source=github&utm_medium=repo&utm_campaign=crawl) · [企业网站设计](https://dayanqianji.com/website/?utm_source=github&utm_medium=repo&utm_campaign=crawl) · [49Grid](https://49grid.com/)

全部基于 **Python 3.9+ 纯标准库**编写（零第三方 pip 包、零 API Key、离线毫秒级可跑，12 把行业精算器均支持 `--demo` 实测报表与 `--json` 管道输出）：

| 脚本路径 | 适用领域 | 确定性核算 / 阻断内容 |
| :--- | :--- | :--- |
| `scripts/dayan_contract_quickscan.py` | 乙方法务排雷 | 秒扫合同「背靠背付款 / 无限连带赔偿 / 源码归甲方 / 逾期不验收」黑灯霸王条款 |
| `scripts/dayan_humanize_lint.py` | 外发净稿门禁 | 量化中文「AI 塑料味指数（0–100）」并阻断未删净的演讲备注与待填占位词 |
| `scripts/dayan_html_compiler.py` | 高管看板编译 | 将任意 Markdown 编译为无 `.eyebrow` 倒挂、`<h1>` 直出的 `#1B365D` 单文件 HTML |
| `scripts/dayan_skill_finder.py` | 离线技能检索 | 按业务痛点词离线秒搜全仓 180 枚净版技能 |
| `scripts/industry/liquid_cooling_uqd_calc.py` | AI 算力液冷 | 机柜冷却液流量 LPM、UQD 快接头压降 $C_v$ 与机房露点防凝露红牌校核 |
| `scripts/industry/semi_fab_coa_yield_calc.py` | 半导体耗材 | 石英/碳化硅部件 CoA 痕量金属 `ppb` 卡位与脆硬精密加工良率倒推核价 |
| `scripts/industry/transformer_bom_quote_guard.py` | 电网变压器出海 | 取向硅钢/铜价联动调价公式与欧美 IEC/IEEE 空载负载超耗罚金 TOC 精算 |
| `scripts/industry/ev_station_tco_calc.py` | 电动重卡超充站 | 两部制电价「按变压器容量 vs 按实际最大需量」临界点与静态回本周期测算 |
| `scripts/industry/gjb_kit_shortage_audit.py` | 精密制造与私有算力 | 多工序特种外协齐套木桶短板预警 + 物理断网机房大模型权重与 KV 显存精算 |
| `scripts/industry/peptide_spps_yield_calc.py` | 多肽生物医药 CDMO | 固相合成偶联步收率指数衰减（$y^N$）、树脂溶剂损耗与公斤级阶梯保本报价 |
| `scripts/industry/med_udi_fda510k_check.py` | 医疗器械出海 | GS1 GTIN-14 模 10 校验位核验与北美 DME 医保 HCPCS 渠道毛利瀑布倒推 |
| `scripts/industry/ship_cii_drydock_calc.py` | 远洋航运与坞修 | 船舶 IMO-CII 碳强度年度评级测算与修船厂坞修换钢板 VO 变更计价 |
| `scripts/industry/pool_pump_filter_roi_calc.py` | 变频泳池泵出海 | 北美 DOE 能效变频泵相似定律省电回本测算与 SPA 替换滤芯螺纹/折数核验 |
| `scripts/industry/gb7718_oem_quote_guard.py` | 食品餐饮供应链 OEM | 预包装标签合规风险扫描与炒制挥发失水三档得率保本核价 |
| `scripts/industry/cis_export_doc_checker.py` | 工程机械与跨境铁路 | 17 位 VIN 车架号模 11 校验位核查与国际铁路联运 SMGS 运单箱单交叉核单 |
| `scripts/industry/vet_dose_compliance_check.py` | 专科宠物医疗 | 犬猫体表面积 BSA（$m^2$）窄治疗窗安全剂量上限与兽药合规风险核查 |

---

## 📚 180 枚零广告净版实战技能与 29 支多智能体专家团收纳总览

> **净版承诺（`v2.0.0`）**：全仓 `skills/*/SKILL.md`（180 枚）与 `plugins/`（29 支多智能体专家团）已 100% 移除一切强制启动横幅、文末商业推广话术、手机号与外部问卷链接，仅保留纯粹的 MIT 硬核业务与工程方法论。完整 180 枚逐条清单亦可通过 `python3 scripts/dayan_skill_finder.py` 或 [`docs/DOUBAO-VOLCENGINE-GUIDE.md`](./docs/DOUBAO-VOLCENGINE-GUIDE.md) 查阅。

<details open>
<summary><strong>一、AI 工程架构、对抗审代码、高管呈现与通用管理组（66 枚核心基座技能）</strong></summary>

- **成稿与高管呈现（6 枚）**：`dayan-humanize-pro`（三段溶图去 AI 味）、`dayan-business-html`（`#1B365D` 深蓝单文件看板）、`dayan-svg-diagram`（手算坐标零重叠 SVG）、`dayan-slide-deck`（一页一结论 16:9 演示架构）、`dayan-copywriting-pro`（B2B 买方账面转化文案）、`dayan-content-radar`（第一性原理行业拆解长文）。
- **AI 工程与防幻觉知识库（12 枚）**：`dayan-ai-bible-ae86`（工程圣经 25 律与 AE86 物理边界）、`dayan-code-adversary`（只读三眼对抗审 PR）、`dayan-rag-guardrail-kb`（四态兜错企业知识库）、`dayan-multi-agent-arch`（规则优先砍伪多智能体）、`dayan-prompt-contract`（生产级提示词契约）、`dayan-dify-coze-troubleshooter`、`dayan-local-llm-hardware-sizer`、`dayan-ai-data-security-policy`、`dayan-kb-clean-data-governor`、`dayan-erp-crm-agent-bridge`、`dayan-fde-pilot-prd-writer`、`dayan-legacy-excel-cleaner`。
- **合同排雷、招投标与现金流经营（18 枚）**：`dayan-contract-4way-audit`（交付/财务/法务/销售四视角审合同）、`dayan-bid-scoring-loop`（写手+独立只读评委模拟打分闭环）、`dayan-tender-redline-audit`、`dayan-cashflow-13week-radar`（13 周滚动现金流压测）、`dayan-ar-collection-escalator`（分级催收与证据链锁定）、`dayan-supplier-price-slasher`（BOM 同口径核价比价）、`dayan-loss-line-stop-bleed`、`dayan-partner-equity-guard`、`dayan-sales-commission-design`、`dayan-oa-doc-cross-checker`、`dayan-zhuanjingtexin-grant`、`dayan-sichuan-token-voucher-roi` 等。
- **战略降秩、组织萃取与行业运营（30 枚）**：`dayan-rank-reducer`（七步递归降秩引擎）、`dayan-private-board`（六幕式高管私董会）、`dayan-exec-stress-test`（六高管反方压测）、`dayan-org-ai-ct`、`dayan-sop-extractor-master`（销冠/老师傅隐性经验转 SOP）、`dayan-exec-hiring-bs-detector`、`dayan-weekly-report-truth`、`dayan-meeting-to-accountability`、`dayan-okr-kpi-decomposer`、`dayan-geo-ai-seo`、`dayan-geo-visibility-check`、`dayan-chain-store-geo-auditor`、`dayan-factory-8d-quality`、`dayan-factory-bom-shortage`、`dayan-construction-claim-audit`、`dayan-freight-customs-checker`、`dayan-b2b-export-inquiry-quoter`、`dayan-export-spec-sync`、`dayan-ecommerce-roi-teardown`、`dayan-restaurant-chain-audit`、`dayan-clinic-dental-retention`、`dayan-edu-institution-renewal`、`dayan-hotel-homestay-revpar`、`dayan-cold-chain-batch-margin`、`dayan-agri-food-trace-spec` 等。

</details>

<details>
<summary><strong>二、19 大高技术门槛与实体制造/出海垂直赛道专精组（114 枚行业技能 + 19 支行业专家团）</strong></summary>

每个垂直赛道均按「法定国标/国际标准锚定 + 核心精算公式 + 红线阻断核查表」构建（每组 6 枚专精技能，同步封装于 `plugins/` 多智能体团队）：
1. **AI 算力中心液冷与 CDU 热管理**（`dayan-lc-*` · 6 枚）
2. **出海电网变压器与高低压成套设备**（`dayan-grid-*` · 6 枚）
3. **半导体石英/碳化硅精密耗材加工**（`dayan-semi-*` · 6 枚）
4. **航空与高可靠精密机加工（GJB 齐套/首件 FAI/不出域算力）**（`dayan-aero-*` · 6 枚）
5. **电动重卡兆瓦超充站与车队投建营**（`dayan-ev-*` · 6 枚）
6. **离网微电网与海外工商业光储柴 EPC**（`dayan-mg-*` · 6 枚）
7. **多肽与生物医药 CDMO 工艺核价及 GMP 审计**（`dayan-pep-*` · 6 枚）
8. **康复医疗器械欧美出海（UDI / FDA 510k / MDR / DME 医保）**（`dayan-rehab-*` · 6 枚）
9. **义齿数字化加工中心欧美外贸**（`dayan-dlab-*` · 6 枚）
10. **远洋船舶干船坞修、IMPA 备件与 IMO-CII 碳合规**（`dayan-ship-*` · 6 枚）
11. **贵金属废催化剂回收火法湿法抽样与套保计价**（`dayan-pm-*` · 6 枚）
12. **CMA 第三方检验检测与环评实验室管理**（`dayan-cma-*` / `dayan-env-*` · 6 枚）
13. **欧美变频泳池设备与替换滤芯跨境出海**（`dayan-pool-*` · 6 枚）
14. **二手车与工程机械中亚/俄语区铁路出口**（`dayan-cis-*` · 6 枚）
15. **复合调味品与餐饮连锁定制 OEM 研发核价**（`dayan-food-*` · 6 枚）
16. **工程总包 EPC 签证索赔、劳务实名与竣工抗审减**（`dayan-epc-*` · 6 枚）
17. **政企信创系统集成售前 PoC 与验收回款风控**（`dayan-it-*` · 6 枚）
18. **专科宠物医院重症剂量安全与药房周转**（`dayan-vet-*` · 6 枚）
19. **口腔与轻医美合规留存、耗卡预警与器械资质核验**（`dayan-dental-*` / `dayan-aesthetic-*` · 6 枚）

</details>

---

## 🗺️ Star 里程碑持续开源路线图

- [x] **`v2.0.0` 净版首发**：`AE86` 防脑腐与 `100x` 原码打假协议、Playwright `verify_layout_density.py` 几何排版门禁、深海蓝/暖宣纸双 `DESIGN.md`、7 总监 OPC 分权架构图谱、16 把标准库精算器与 180 枚零广告净版技能。
- [ ] **⭐ 1,000 Stars 解锁**：开源 **`dayan-harness` 多波次上下文水位守护引擎** —— 自动 Token 水位监控钩子、分波立项门禁 CLI 与跨会话无损续航卡（`dyc`）。
- [ ] **⭐ 3,000 Stars 解锁**：开源 **企业脏乱历史 Excel 台账与三单对账清洗套件** —— 零误删同名异写客商归一、规格单位拆列与采购/入库/发票自动核销 Python 工具包。
- [ ] **⭐ 5,000 Stars 解锁**：开源 **7 总监跨模型本地消息总线 + BM25/向量混合兜错 RAG 参考服务端** —— 检索前权限硬隔离、超期制度自动熔断与 `Claude / Codex / Gemini` 跨模型会话保险库。

---

## 📄 开源协议与作者署名

MIT License © 2026 Keyang Lei (雷可扬) · 49Grid · 大衍千机 (成都大衍千机科技有限公司) · [https://dayanqianji.com](https://dayanqianji.com) · [https://49grid.com](https://49grid.com)
