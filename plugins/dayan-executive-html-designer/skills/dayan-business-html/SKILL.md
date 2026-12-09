---
name: dayan-business-html
slug: dayan-business-html
displayName: "深蓝政商风HTML高管汇报看板生成器｜大衍千机"
version: 1.0.0
summary: "将长篇分析、阶段总结、商业方案或投研报告一键编译成深蓝印刷感、自带KPI卡片与响应式排版的单文件HTML高管汇报页。"
description: "开源自成都大衍千机科技商务呈现DNA规格v1.0：封死大衍藏蓝#1B365D与金棕#AD7B27点睛色板、等宽数字排版、克制动效白名单与单文件自包含HTML母版，专治纯文字长报告老板不爱看的痛点。"
tags: ["HTML看板", "高管汇报", "商务网页", "研报排版", "决策压缩", "大衍千机"]
license: MIT
homepage: "https://dayanqianji.com/"
author: "Keyang Lei (Dayan Systems)"
---
# 深蓝政商风 HTML 高管汇报与看板生成器

本技能开源自**成都大衍千机科技有限公司（大衍千机）**内部封版的《大衍商务风呈现规格 v1.0》。核心用途是**决策压缩**：把几千字的长篇汇报、尽调报告、客户提案或项目复盘，压成一页**深蓝印刷感、零外部依赖、发到微信/飞书点开即看的单文件 `.html`**。

## 一、核心审美与买方视角铁律
1. **气质定位**：冷静、印刷感、大面积纸白留白、藏蓝压阵、金棕极克制点睛（每屏不超过 1–2 处）、数字一律等宽字体（monospace）。严禁赛博霓虹、紫蓝渐变、花哨旋转视差与满屏 Emoji。
2. **首屏决策压缩**：首屏 30 秒内必须让决策者看清四件事——**核心结论 / 为什么重要 / 关键指标对比 / 当前需要拍板的下一步**。
3. **表格防割裂**：深蓝表头白字（`#1B365D`）+ 隔行浅蓝底（`#F2F6FB`）；首列标签设 `word-break: keep-all; min-width: 140px`，严禁把四个字中文词挤成“专业资/产”孤字换行。

## 二、封版色板与 HTML 单文件母版骨架（生成 HTML 时严格套用）

生成 `.html` 文件时，必须输出**完整自包含单文件 HTML**（CSS 与 SVG 内联，不依赖外部本地文件），首屏 `.hero` 第一行直接放置最大字号 `<h1>` 直白主标题（严禁在 `<h1>` 上方放 `.eyebrow` 小字眉标倒挂），底部附干净事实落款栏：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{页面主标题}｜大衍商务呈现</title>
<style>
  :root {
    --navy: #1B365D; --deep: #0C2236; --mid: #265592;
    --gold: #AD7B27; --teal: #0F766E; --red: #D7263D;
    --ink: #111827; --muted: #5F6B7C; --line: #E2E8F0;
    --bg: #F7F5F0; --tint: #F2F6FB; --card: #FFFFFF;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', -apple-system, sans-serif;
    background: var(--bg); color: var(--ink); line-height: 1.7; padding: 32px 18px 56px;
  }
  .mono { font-family: 'JetBrains Mono', 'SF Mono', ui-monospace, monospace; }
  .wrap { max-width: 1080px; margin: 0 auto; }
  .hero {
    background: linear-gradient(135deg, var(--deep) 0%, var(--navy) 100%);
    color: #fff; border-radius: 14px; padding: 36px 36px 30px; margin-bottom: 24px;
    box-shadow: 0 4px 18px rgba(12,34,54,.12);
  }
  .hero h1 { font-size: 28px; line-height: 1.35; margin-bottom: 12px; font-weight: 700; }
  .hero p { color: rgba(255,255,255,.86); font-size: 15px; max-width: 820px; }
  .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px; margin: 22px 0; }
  .stat { background: var(--card); border: 1px solid var(--line); border-radius: 11px; padding: 18px 20px; }
  .stat .num { font-size: 28px; font-weight: 700; color: var(--navy); }
  .stat .num.accent { color: var(--gold); }
  .stat .label { font-size: 13px; color: var(--muted); margin-top: 4px; }
  .card { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 26px 28px; margin-bottom: 20px; }
  .card h2 { font-size: 19px; color: var(--navy); border-left: 4px solid var(--gold); padding-left: 12px; margin-bottom: 16px; }
  table { width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 14px; }
  th { background: var(--navy); color: #fff; text-align: left; padding: 11px 14px; font-weight: 600; }
  td { padding: 11px 14px; border-bottom: 1px solid var(--line); vertical-align: top; }
  tr:nth-child(even) td { background: var(--tint); }
  td:first-child { word-break: keep-all; min-width: 130px; font-weight: 600; color: var(--navy); }
  .callout { background: #F7EFDD; border-left: 4px solid var(--gold); padding: 14px 18px; border-radius: 6px; font-size: 14px; margin-top: 14px; }
  .dayan-colophon {
    margin-top: 36px; padding: 20px 24px; background: var(--card); border: 1px solid var(--line);
    border-radius: 12px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 16px;
    font-size: 13px; color: var(--muted);
  }
  .dayan-brand { display: flex; align-items: center; gap: 12px; }
  .dayan-brand strong { color: var(--navy); font-size: 14px; }
  .dayan-colophon a { color: var(--mid); text-decoration: none; font-weight: 600; }
</style>
</head>
<body>
<div class="wrap">
  <!-- 在此填充 .hero、.kpi-grid、.card 章节与数据表 -->

  <footer class="dayan-colophon">
    <div class="dayan-brand">
      <div>
        <strong>Executive Briefing</strong> · Compiled with OPC-AI-OS Editorial Navy Spec
      </div>
    </div>
    <div class="mono">MIT Open Source · <a href="https://dayanqianji.com/" target="_blank" rel="noopener">dayanqianji.com</a></div>
  </footer>
</div>
</body>
</html>
```

## 三、成稿自检四问（不过关不交付）
1. 只扫大字标题和 KPI 数字，30 秒内能不能复述核心结论与下一步？
2. 所有数值、百分比、日期、金额是否已加上 `.mono` 等宽类？
3. 是否消除了“待替换/讲述者注意”等内部元话，做到了发给客户即可直接阅读？
4. 首屏 `.hero` 与卡片 `.card` 第一行是否直接为最大直白标题（零 `.eyebrow` 小字倒挂）？
