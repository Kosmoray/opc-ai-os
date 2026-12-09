#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
peptide_spps_yield_calc.py — 医药多肽固相合成(SPPS)多步收率衰减、公斤级投料与三档核价器 (Zero-Dependency CLI)
精算固相多肽合成 N 步偶联总收率指数衰减 (Y_chain = avg_step_yield ** n_couplings)、裂解与制备 HPLC
纯化回收率、Fmoc 保护氨基酸过量当量(如 3.0 eq)公斤级树脂投料耗量、乙腈溶剂消耗及
10g / 100g / 1kg 三档保本毛利报价红线。

Author: Keyang Lei · Dayan Systems (https://dayanqianji.com/) · MIT License

用法:
  python3 scripts/industry/peptide_spps_yield_calc.py --demo
  python3 scripts/industry/peptide_spps_yield_calc.py --demo --json
  python3 scripts/industry/peptide_spps_yield_calc.py --couplings 30 --step-yield 0.985 --target-g 1000
"""

import argparse
import json
import pathlib
import sys
from typing import Any, Dict

FOOTER_SIGN = "OPC-AI-OS · MIT Open Source | Dayan Systems (https://dayanqianji.com/)"

DEMO_PEPTIDE_PROJECT: Dict[str, Any] = {
    "project_name": "海外 Biotech GLP-1 类 31-mer 长链多肽原料药中间体 SPPS 公斤级 CDMO 核价",
    "n_couplings": 30,
    "avg_step_yield": 0.982,
    "cleavage_yield": 0.86,
    "hplc_purification_yield": 0.50,
    "target_pure_g": 1000.0,
    "target_mw_g_mol": 3480.0,
    "avg_fmoc_aa_mw_g_mol": 390.0,
    "resin_loading_mmol_g": 0.45,
    "aa_equiv_excess": 3.0,
    "dmf_l_per_kg_resin_per_step": 16.0,
    "acn_l_per_g_pure_peptide": 1.10,
    "cost_rates_usd": {
        "resin_per_kg": 420.0,
        "fmoc_aa_avg_per_kg": 260.0,
        "coupling_reagents_per_mol_aa": 18.0,
        "dmf_and_waste_disposal_per_l": 3.60,
        "hplc_acn_and_waste_per_l": 4.80,
        "synthesis_hplc_lyo_machine_per_g_ scale_base": 12.0,
        "qc_lcms_release_fixed_per_batch": 4500.0,
    },
    "target_gross_margin": 0.42,
}


def _calc_single_scale_cost(
    pure_g: float,
    y_overall: float,
    n_couplings: int,
    target_mw: float,
    fmoc_mw: float,
    resin_loading: float,
    aa_eq: float,
    dmf_rate_l: float,
    acn_rate_l: float,
    rates: Dict[str, float],
    target_margin: float,
) -> Dict[str, float]:
    n_residues = n_couplings + 1
    target_mol = pure_g / target_mw
    starting_resin_mol = target_mol / y_overall
    # resin_loading mmol/g == mol/kg
    resin_kg = starting_resin_mol / resin_loading
    total_aa_mol = starting_resin_mol * n_residues * aa_eq
    fmoc_aa_kg = (total_aa_mol * fmoc_mw) / 1000.0

    dmf_liters = resin_kg * n_residues * dmf_rate_l
    acn_liters = pure_g * acn_rate_l

    mat_cost = (
        resin_kg * float(rates.get("resin_per_kg", 420.0))
        + fmoc_aa_kg * float(rates.get("fmoc_aa_avg_per_kg", 260.0))
        + total_aa_mol * float(rates.get("coupling_reagents_per_mol_aa", 18.0))
        + dmf_liters * float(rates.get("dmf_and_waste_disposal_per_l", 3.60))
        + acn_liters * float(rates.get("hplc_acn_and_waste_per_l", 4.80))
    )

    # 合成釜与高压制备柱冻干机时随规模呈非线性规模效应
    if pure_g <= 20.0:
        mfg_labor_usd = 3200.0 + pure_g * 45.0
    elif pure_g <= 200.0:
        mfg_labor_usd = 6800.0 + pure_g * 26.0
    else:
        mfg_labor_usd = 16500.0 + pure_g * 14.0

    qc_fixed = float(rates.get("qc_lcms_release_fixed_per_batch", 4500.0))
    breakeven_total_usd = mat_cost + mfg_labor_usd + qc_fixed
    target_quote_total_usd = breakeven_total_usd / (1.0 - target_margin)

    return {
        "scale_pure_g": round(pure_g, 2),
        "starting_resin_kg": round(resin_kg, 3),
        "fmoc_aa_total_kg": round(fmoc_aa_kg, 3),
        "dmf_solvent_liters": round(dmf_liters, 1),
        "acn_solvent_liters": round(acn_liters, 1),
        "breakeven_total_usd": round(breakeven_total_usd, 2),
        "breakeven_per_g_usd": round(breakeven_total_usd / pure_g, 2),
        "target_quote_total_usd": round(target_quote_total_usd, 2),
        "target_quote_per_g_usd": round(target_quote_total_usd / pure_g, 2),
    }


def calculate_peptide_spps_economics(params: Dict[str, Any]) -> Dict[str, Any]:
    """精算多肽 SPPS 指数收率衰减、公斤级物料溶剂账本及克/百克/公斤三档报价。"""
    project_name = str(params.get("project_name", "医药多肽 SPPS 收率与 CDMO 阶梯核价"))
    n_couplings = int(params["n_couplings"])
    step_yield = float(params["avg_step_yield"])
    cleavage_y = float(params.get("cleavage_yield", 0.85))
    hplc_y = float(params["hplc_purification_yield"])
    target_g = float(params.get("target_pure_g", 1000.0))

    target_mw = float(params.get("target_mw_g_mol", 3480.0))
    fmoc_mw = float(params.get("avg_fmoc_aa_mw_g_mol", 390.0))
    resin_loading = float(params.get("resin_loading_mmol_g", 0.45))
    aa_eq = float(params.get("aa_equiv_excess", 3.0))
    dmf_l = float(params.get("dmf_l_per_kg_resin_per_step", 16.0))
    acn_l = float(params.get("acn_l_per_g_pure_peptide", 1.10))
    rates = params.get("cost_rates_usd", DEMO_PEPTIDE_PROJECT["cost_rates_usd"])
    target_margin = float(params.get("target_gross_margin", 0.42))

    if n_couplings <= 0 or not (0.50 <= step_yield <= 1.0) or not (0.05 <= hplc_y <= 1.0):
        raise ValueError("偶联步数须 > 0，单步收率须在 0.50~1.0，HPLC 纯化回收率须在 0.05~1.0")
    if resin_loading <= 0 or aa_eq < 1.0 or not (0.0 <= target_margin < 0.85):
        raise ValueError("树脂替代度、氨基酸过量当量与目标毛利率参数超出合理物理区间")

    y_chain = step_yield ** n_couplings
    y_crude = y_chain * cleavage_y
    y_overall = y_crude * hplc_y

    primary_scale = _calc_single_scale_cost(
        target_g, y_overall, n_couplings, target_mw, fmoc_mw, resin_loading, aa_eq, dmf_l, acn_l, rates, target_margin
    )
    tiers = {
        "10g_discovery": _calc_single_scale_cost(
            10.0, y_overall, n_couplings, target_mw, fmoc_mw, resin_loading, aa_eq, dmf_l, acn_l, rates, target_margin
        ),
        "100g_tox_cmc": _calc_single_scale_cost(
            100.0, y_overall, n_couplings, target_mw, fmoc_mw, resin_loading, aa_eq, dmf_l, acn_l, rates, target_margin
        ),
        "1kg_gmp_pilot": _calc_single_scale_cost(
            1000.0, y_overall, n_couplings, target_mw, fmoc_mw, resin_loading, aa_eq, dmf_l, acn_l, rates, target_margin
        ),
    }

    red_cards = []
    warnings = []
    if step_yield < 0.965 or y_overall < 0.12:
        red_cards.append(
            {
                "code": "SPPS_EXPONENTIAL_YIELD_COLLAPSE",
                "title": "长链逐级偶联收率崩塌红牌（粗肽缺失序列杂质淹没主峰）",
                "message": (
                    f"{n_couplings} 步偶联平均收率 {step_yield*100:.2f}% -> 链组装收率跌至 {y_chain*100:.1f}%，全流程总摩尔收率仅 {y_overall*100:.2f}%！"
                    "严禁按常规线性直连硬投公斤级大釜，必须拆分为伪脯氨酸二肽(Pseudoproline)或固液混合片段缩合(Hybrid SPPS+LPPS)！"
                ),
            }
        )
    elif n_couplings >= 25 and y_overall < 0.25:
        warnings.append(
            {
                "code": "LONG_PEPTIDE_SOLVENT_BURDEN",
                "title": "长肽纯化回收偏低与乙腈/DMF危废高成本黄灯预警",
                "message": (
                    f"全流程总摩尔收率 {y_overall*100:.2f}%，交付 1kg 纯肽需消耗约 {tiers['1kg_gmp_pilot']['dmf_solvent_liters']:,.0f}L DMF 与 "
                    f"{tiers['1kg_gmp_pilot']['acn_solvent_liters']:,.0f}L 乙腈，报价必须足额计提溶剂精馏回收或危废焚烧费！"
                ),
            }
        )

    if red_cards:
        status = "RED"
        verdict = "🔴 红牌工艺阻断（指数衰减导致总收率过低，未改成片段缩合前严禁按固定一口价接公斤级订单！）"
    elif warnings:
        status = "YELLOW"
        verdict = "🟡 黄灯审慎核价（长链合成溶剂与过量氨基酸消耗巨大，须锁定疏水位点双偶联预案）"
    else:
        status = "GREEN"
        verdict = f"🟢 绿灯稳健放行（全流程总摩尔收率 {y_overall*100:.1f}% 受控，可按三档阶梯报价对外竞标）"

    return {
        "project_name": project_name,
        "status": status,
        "verdict": verdict,
        "yield_waterfall": {
            "amino_acid_length": n_couplings + 1,
            "n_couplings": n_couplings,
            "avg_step_yield_pct": round(step_yield * 100.0, 2),
            "chain_assembly_yield_pct": round(y_chain * 100.0, 2),
            "cleavage_yield_pct": round(cleavage_y * 100.0, 2),
            "hplc_purification_yield_pct": round(hplc_y * 100.0, 2),
            "overall_molar_yield_pct": round(y_overall * 100.0, 2),
        },
        "requested_scale_bom": primary_scale,
        "tier_quotes": tiers,
        "red_cards": red_cards,
        "warnings": warnings,
        "powered_by": "OPC-AI-OS · Dayan Systems (https://dayanqianji.com/)",
    }


def render_cli_report(res: Dict[str, Any]) -> str:
    yw = res["yield_waterfall"]
    bom = res["requested_scale_bom"]
    tq = res["tier_quotes"]

    lines = [
        "=" * 86,
        "🧬 大衍千机 · 医药多肽固相合成(SPPS)指数收率衰减 & 公斤级 CDMO 三档核价表",
        f"   项目名称 : {res['project_name']}",
        "=" * 86,
        f"• 工艺核价结论 : {res['verdict']}",
        "-" * 86,
        "【一、SPPS 多步偶联指数衰减瀑布 (Y_chain = Step_Yield ^ N)】",
        f"  • 序列与偶联数 : {yw['amino_acid_length']}-mer 多肽 ({yw['n_couplings']} 步偶联)  |  单步平均偶联收率: {yw['avg_step_yield_pct']:.2f}%",
        f"  • 收率三级跳水 : 固相链组装 {yw['chain_assembly_yield_pct']:.2f}% × 酸解裂解 {yw['cleavage_yield_pct']:.1f}% × 制备HPLC冻干 {yw['hplc_purification_yield_pct']:.1f}%",
        f"  • 总摩尔净收率 : {yw['overall_molar_yield_pct']:.2f}% （每产出 1 mol 高纯肽，起始树脂须担载 {1.0/(yw['overall_molar_yield_pct']/100.0):.2f} mol！）",
        "-" * 86,
        f"【二、目标交付量 ({bom['scale_pure_g']:,.0f} g 纯品) 公斤级物料与危废溶剂消耗底账】",
        f"  • 固相载体树脂 : {bom['starting_resin_kg']:.3f} kg  |  Fmoc-保护氨基酸总耗: {bom['fmoc_aa_total_kg']:.3f} kg",
        f"  • 溶剂与废液量 : DMF 洗涤脱保 {bom['dmf_solvent_liters']:,.1f} L  |  制备色谱级乙腈(ACN) {bom['acn_solvent_liters']:,.1f} L",
        "-" * 86,
        "【三、10g / 100g / 1kg 三档 CDMO 保本成本与目标毛利报价红线】",
    ]
    for label, key in [("10g  毒理克级", "10g_discovery"), ("100g CMC百克", "100g_tox_cmc"), ("1kg  临床公斤", "1kg_gmp_pilot")]:
        t = tq[key]
        lines.append(
            f"  ▪ [{label}] 保本底线: ${t['breakeven_total_usd']:>10,.2f} (${t['breakeven_per_g_usd']:>6.2f}/g)"
            f"  |  建议对外报价: ${t['target_quote_total_usd']:>10,.2f} (${t['target_quote_per_g_usd']:>6.2f}/g)"
        )

    if res["red_cards"] or res["warnings"]:
        lines.append("-" * 86)
        lines.append("【四、合成工艺与成本失控预警】")
        for rc in res["red_cards"]:
            lines.append(f"  ❌ [{rc['code']}] {rc['title']}: {rc['message']}")
        for wn in res["warnings"]:
            lines.append(f"  ⚠️  [{wn['code']}] {wn['title']}: {wn['message']}")

    lines.extend(
        [
            "-" * 86,
            "⚖️  合规底线 : 正式对外 CDMO 报价及杂质谱承诺限度（ICH Q3A/M7）须经工艺研发总监与 QA 负责人联合签字确认。",
            FOOTER_SIGN,
            "=" * 86,
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="大衍千机 · 医药多肽固相合成(SPPS)收率衰减与公斤级核价器 (https://dayanqianji.com/)"
    )
    parser.add_argument("--demo", action="store_true", help="运行 31-mer GLP-1 多肽公斤级 CDMO 核价演示")
    parser.add_argument("--input", type=str, help="读取外部 JSON 测算参数文件")
    parser.add_argument("--couplings", type=int, help="偶联总步数 N (残基数 - 1)")
    parser.add_argument("--step-yield", type=float, help="单步平均偶联收率 (如 0.985)")
    parser.add_argument("--hplc-yield", type=float, help="制备 HPLC 纯化冻干回收率 (如 0.52)")
    parser.add_argument("--target-g", type=float, help="目标纯肽交付克重 (g)")
    parser.add_argument("--aa-eq", type=float, help="每步 Fmoc-AA 投料摩尔过量当量 (如 3.0)")
    parser.add_argument("--json", action="store_true", help="输出结构化 JSON")
    args = parser.parse_args()

    params = json.loads(json.dumps(DEMO_PEPTIDE_PROJECT))
    if args.input:
        p = pathlib.Path(args.input)
        if not p.is_file():
            print(f"参数文件不存在: {p}", file=sys.stderr)
            sys.exit(1)
        params.update(json.loads(p.read_text(encoding="utf-8")))

    overrides = {
        "n_couplings": args.couplings,
        "avg_step_yield": args.step_yield,
        "hplc_purification_yield": args.hplc_yield,
        "target_pure_g": args.target_g,
        "aa_equiv_excess": args.aa_eq,
    }
    for k, v in overrides.items():
        if v is not None:
            params[k] = v

    res = calculate_peptide_spps_economics(params)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render_cli_report(res))


if __name__ == "__main__":
    main()
