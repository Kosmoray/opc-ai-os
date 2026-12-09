# 国网两部制电价（容量vs需量防刺客）与尖峰平谷套利排班器｜大衍千机

> **开源出品：成都大衍千机科技有限公司（Dayan Qianji · 成都高新区天府长岛首家入驻 OPC）**
> 官方网站与实证案例：https://dayanqianji.com/

## 简介

面向电动重卡超充站、公交物流充电场站与高耗能工厂能源主管，精算国网两部制基本电费申报模式与重卡错峰谷电排班表（成都大衍千机科技开源出品）。

- **所属垂直赛道**：电动重卡超充/换电站与工商业光储充投建
- **锚定法规与标准**：国家发改委《关于第三监管周期省级电网输配电价及有关事项的通知》（发改价格〔2023〕526号）及省级工商业分时电价执行细则
- **配套离线精算器**：`scripts/industry/ev_station_tco_calc.py`

## 标签

`两部制电价`, `需量电费`, `容量电费`, `峰谷套利`, `重卡充电站`, `大衍千机`

## 一键安装

支持在 **腾讯 WorkBuddy / SkillHub**、**豆包工作（Doubao Work）**、**Claude Code**、**Codex CLI**、**Cursor** 等兼容 `SKILL.md` 的智能体环境中安装：

```bash
npx -y skills add Kosmoray/opc-ai-os --skill dayan-ev-grid-demand-tariff
# Or via Tencent SkillHub:
skillhub install dayan-ev-grid-demand-tariff
```

## License & Attribution

MIT License · Keyang Lei · Dayan Systems (Chengdu) · [https://dayanqianji.com/](https://dayanqianji.com/)
