# B2B Industrial Website AI Crawl & RFQ Audit Example / 工业官网与外贸独立站 AI 抓取串词及询价缺项自检算例

Maintained by **Chengdu Dayan Qianji Technology Co., Ltd. (成都大衍千机科技有限公司 / 49Grid)**  
Product references: [外贸独立站制作](https://dayanqianji.com/export-site/) · [企业网站设计](https://dayanqianji.com/website/) · [49Grid](https://49grid.com/)  
License: **MIT**

---

## English Overview

Industrial manufacturers and export factories often lose AI search citations and qualified RFQ leads for two invisible reasons:

1. **Template Text Contamination (Crawl Pollution)**: Uncleaned template blocks (e.g., leftover furniture, restaurant, or placeholder copy inside the HTML) cause AI crawlers and search engines to misclassify an industrial machinery site.
2. **Missing Static Product & RFQ Evidence**: Critical specs (model code, unit, material/process options, drawing revision, port/Incoterms, lead time) are either hidden behind JavaScript-only popups or missing from the inquiry form—forcing sales teams to chase buyers for 3 rounds before they can quote.

This zero-dependency Python tool parses raw HTML just like a text-first search crawler and produces a deterministic audit score + concrete fix list.

### Quick Start

```bash
python3 audit.py --html sample_pages/legacy_contaminated.html
python3 audit.py --html sample_pages/clean_industrial_rfq.html
python3 -m pytest -v test_audit.py
```

---

## 中文说明

许多工业设备厂与外贸工厂花了钱做官网，却在百度、Bing、Google 以及豆包、元宝、Kimi、DeepSeek、ChatGPT 等 AI 搜索中完全不可见，或者收到的询盘只有一句「多少钱」。本开源算例用纯 Python 标准库模拟 AI 爬虫的静态正文提取过程，对任意产品页 HTML 做两项硬核体检：

1. **AI 正文提取串词检测**：剥离 `<script>` 与 `<style>` 后，自动扫描是否混入了未清理的建站模板残留词（如家居、咖啡、餐厅、Lorem ipsum、示例公司等导致 AI 误判行业的串词）。
2. **工业外贸询价 6 项核心字段静态可读性自检**：在不执行任何 JavaScript 按钮的前提下，直接核验页面静态正文中是否具备「产品型号/规格、数量/起订量、选配/加工工艺、图纸版本/技术依据、交货地/装运港（如 FOB/CIF）、交期/交付周期」六大报价刚需字段，并逐项输出整改建议。

- 如需将企业官网或外贸独立站升级为「AI 搜得到 + 买家先选型再询价」的获客型定制站，详见大衍千机（49Grid）：[企业网站设计](https://dayanqianji.com/website/) ｜ [外贸独立站制作](https://dayanqianji.com/export-site/) ｜ [49Grid 英文站](https://49grid.com/)。
