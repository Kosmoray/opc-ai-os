#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
med_udi_fda510k_check.py — 医疗器械 GS1 UDI(GTIN-14 Mod-10)真伪核验 & 北美 DME 医保扣点倒推器 (Zero-Dependency CLI)
实现 GS1 GTIN-14 (UDI-DI) 第 14 位模 10 (Mod-10 权重 3/1 交替) 校验位真算核验 + YYMMDD 批号效期合法性校验，
以及北美 DME 家用医疗器械经销商基于 Medicare HCPCS 报销上限的渠道扣点倒推与出厂 FOB 保利测算。

Author: Keyang Lei · Dayan Systems (https://dayanqianji.com/) · MIT License

用法:
  python3 scripts/industry/med_udi_fda510k_check.py --demo
  python3 scripts/industry/med_udi_fda510k_check.py --demo --json
  python3 scripts/industry/med_udi_fda510k_check.py --gtin14 10857674002017
"""

import argparse
import calendar
import datetime
import json
import pathlib
import sys
from typing import Any, Dict, Optional

FOOTER_SIGN = "OPC-AI-OS · MIT Open Source | Dayan Systems (https://dayanqianji.com/)"

DEMO_MED_DME_PAYLOAD: Dict[str, Any] = {
    "device_name": "家用双水平无创呼吸机 BiPAP (FDA Class II / HCPCS E0470) 出口北美贴标与 DME 核价",
    "udi_label": {
        # 正确校验位应为 '7' (10857674002017)，此处演示外箱条码印错为 '9' 触发 GUDID 拦截
        "gtin14": "10857674002019",
        "mfg_date_yymmdd": "261115",
        "exp_date_yymmdd": "291114",
        "lot_number": "BP202611A",
        "gudid_submitted": True,
    },
    "dme_reimbursement_waterfall": {
        "hcpcs_code": "E0470",
        "medicare_capped_allowable_usd": 1260.00,
        "dme_provider_margin_pct": 0.48,
        "us_master_distributor_margin_pct": 0.22,
        "ocean_freight_fda_clearance_per_unit_usd": 18.50,
        "import_tariff_rate": 0.00,
        "factory_full_cost_usd": 310.00,
        "min_acceptable_factory_margin_pct": 0.28,
    },
}


def verify_gtin14_mod10(gtin14: str) -> Dict[str, Any]:
    """
    精确核验 GS1 GTIN-14 (UDI-DI) 第 14 位模 10 校验码：
    前 13 位从左至右交替乘以权重 [3, 1, 3, 1, 3, 1, 3, 1, 3, 1, 3, 1, 3]，
    check_digit = (10 - (weighted_sum % 10)) % 10。
    """
    cleaned = str(gtin14 or "").strip()
    if len(cleaned) != 14 or not cleaned.isdigit():
        return {
            "gtin14": cleaned,
            "is_valid": False,
            "expected_check_digit": None,
            "actual_check_digit": cleaned[-1] if cleaned else None,
            "error": f"格式错误：GTIN-14 必须严格为 14 位纯数字（当前长度 {len(cleaned)}）",
        }

    digits = [int(ch) for ch in cleaned]
    weighted_sum = sum(
        d * (3 if idx % 2 == 0 else 1)
        for idx, d in enumerate(digits[:13])
    )
    expected = (10 - (weighted_sum % 10)) % 10
    actual = digits[13]
    ok = actual == expected
    return {
        "gtin14": cleaned,
        "is_valid": ok,
        "weighted_sum": weighted_sum,
        "expected_check_digit": str(expected),
        "actual_check_digit": str(actual),
        "error": None if ok else f"GTIN-14 第 14 位 Mod-10 校验位错误：条码印为 '{actual}'，GS1 算法应为 '{expected}'",
    }


def parse_gs1_yymmdd(yymmdd: str) -> Dict[str, Any]:
    """
    核验 GS1 应用标识符 AI(11)/AI(17) 6 位 YYMMDD 日期合法性。
    支持 GS1 标准特殊约定：DD='00' 代表当月最后一天。
    """
    raw = str(yymmdd or "").strip()
    if len(raw) != 6 or not raw.isdigit():
        return {"raw": raw, "is_valid": False, "iso_date": None, "error": "必须为 6 位数字 YYMMDD"}

    yy = int(raw[0:2])
    mm = int(raw[2:4])
    dd = int(raw[4:6])
    year = 2000 + yy

    if not (1 <= mm <= 12):
        return {"raw": raw, "is_valid": False, "iso_date": None, "error": f"非法月份 '{mm:02d}'"}

    last_day = calendar.monthrange(year, mm)[1]
    actual_day = last_day if dd == 0 else dd
    if not (1 <= actual_day <= last_day):
        return {
            "raw": raw,
            "is_valid": False,
            "iso_date": None,
            "error": f"{year}年{mm:02d}月不存在第 {dd:02d} 日（当月最多 {last_day} 天）",
        }

    dt = datetime.date(year, mm, actual_day)
    return {"raw": raw, "is_valid": True, "iso_date": dt.isoformat(), "date_obj": dt, "error": None}


def evaluate_udi_and_dme_pricing(payload: Dict[str, Any]) -> Dict[str, Any]:
    """执行 FDA UDI 条码校验与北美 DME 医保报销上限逆向扣点核价。"""
    device_name = str(payload.get("device_name", "家用医疗器械 UDI 与北美 DME 渠道核价"))
    udi = payload["udi_label"]
    dme = payload["dme_reimbursement_waterfall"]

    gtin_res = verify_gtin14_mod10(udi["gtin14"])
    mfg_res = parse_gs1_yymmdd(udi["mfg_date_yymmdd"])
    exp_res = parse_gs1_yymmdd(udi["exp_date_yymmdd"])
    gudid_ok = bool(udi.get("gudid_submitted", True))

    red_cards = []
    warnings = []

    if not gtin_res["is_valid"]:
        red_cards.append(
            {
                "code": "INVALID_UDI_GTIN14_CHECK_DIGIT",
                "title": "UDI-DI (GTIN-14) 模 10 校验码错误红牌",
                "message": f"{gtin_res['error']}！美国海关 FDA 系统比对 GUDID 数据库必触发扣货拒收！",
            }
        )
    if not mfg_res["is_valid"] or not exp_res["is_valid"]:
        err_msg = mfg_res["error"] or exp_res["error"]
        red_cards.append(
            {
                "code": "INVALID_GS1_YYMMDD_DATE",
                "title": "UDI-PI 生产日期/失效日期格式非法红牌",
                "message": f"GS1 日期段校验未通过：{err_msg}",
            }
        )
    elif exp_res["date_obj"] <= mfg_res["date_obj"]:
        red_cards.append(
            {
                "code": "EXPIRY_NOT_AFTER_MFG_DATE",
                "title": "失效期早于或等于生产日期逻辑倒挂红牌",
                "message": f"生产日 {mfg_res['iso_date']} >= 失效日 {exp_res['iso_date']}，属重大医疗器械标签缺陷(21 CFR 801)！",
            }
        )

    if not gudid_ok:
        red_cards.append(
            {
                "code": "GUDID_NOT_SUBMITTED",
                "title": "尚未完成美国 FDA GUDID 唯一器械标识数据库上传红牌",
                "message": "发运美国前必须由 Labeler 在 FDA GUDID 提交 DI 记录并过宽限期核验。",
            }
        )

    # 北美 DME 渠道基于 Medicare HCPCS 上限逆向扣点瀑布 (Reverse Waterfall)
    allowable = float(dme["medicare_capped_allowable_usd"])
    dme_margin = float(dme["dme_provider_margin_pct"])
    dist_margin = float(dme["us_master_distributor_margin_pct"])
    freight_usd = float(dme.get("ocean_freight_fda_clearance_per_unit_usd", 18.0))
    tariff_rate = float(dme.get("import_tariff_rate", 0.0))
    factory_cost = float(dme["factory_full_cost_usd"])
    min_fac_margin = float(dme.get("min_acceptable_factory_margin_pct", 0.25))

    max_dme_buy_usd = allowable * (1.0 - dme_margin)
    max_landed_usa_usd = max_dme_buy_usd * (1.0 - dist_margin)
    implied_max_fob_usd = (max_landed_usa_usd - freight_usd) / (1.0 + tariff_rate)

    factory_profit_usd = implied_max_fob_usd - factory_cost
    factory_margin_pct = (factory_profit_usd / implied_max_fob_usd) if implied_max_fob_usd > 0 else -1.0

    # 若砍掉中间总代直接供货区域大型 DME 连锁后的直供最高 FOB
    direct_to_dme_fob_usd = (max_dme_buy_usd - freight_usd) / (1.0 + tariff_rate)
    direct_to_dme_margin_pct = (direct_to_dme_fob_usd - factory_cost) / direct_to_dme_fob_usd

    if factory_margin_pct < 0:
        red_cards.append(
            {
                "code": "DME_CHANNEL_FOB_INVERTED_LOSS",
                "title": "HCPCS 医保天花板下两级分销出厂价严重倒挂亏本红牌",
                "message": (
                    f"扣除 DME({dme_margin*100:.0f}%) 与总代({dist_margin*100:.0f}%) 刚性扣点后，倒推最高 FOB 仅 ${implied_max_fob_usd:.2f} < 工厂成本 ${factory_cost:.2f}！"
                ),
            }
        )
    elif factory_margin_pct < min_fac_margin:
        warnings.append(
            {
                "code": "FACTORY_MARGIN_SQUEEZED_BY_DISTRIBUTOR",
                "title": "两级分销挤压工厂毛利率低于红线黄灯预警",
                "message": (
                    f"传统两级总代模式下倒推最高 FOB=${implied_max_fob_usd:.2f} (工厂毛利仅 {factory_margin_pct*100:.1f}% < 目标 {min_fac_margin*100:.0f}%)；"
                    f"若改为美国本土仓直供区域 DME 连锁，可拿 FOB=${direct_to_dme_fob_usd:.2f} (毛利率跃升至 {direct_to_dme_margin_pct*100:.1f}%)！"
                ),
            }
        )

    mfg_clean = {k: v for k, v in mfg_res.items() if k != "date_obj"}
    exp_clean = {k: v for k, v in exp_res.items() if k != "date_obj"}

    if red_cards:
        status = "RED"
        verdict = f"🔴 红牌阻断出货（检出 {len(red_cards)} 处 UDI 条码校验失败或渠道倒挂红线，严禁装箱报关！）"
    elif warnings:
        status = "YELLOW"
        verdict = "🟡 黄灯渠道优化（UDI 编码合规，建议绕开吃差价总代直切区域 DME 服务商保住毛利）"
    else:
        status = "GREEN"
        verdict = "🟢 绿灯合规高利放行（GS1 UDI 模10与效期精准无误，HCPCS 渠道瀑布各方毛利充足）"

    return {
        "device_name": device_name,
        "status": status,
        "verdict": verdict,
        "udi_validation": {
            "gtin14_check": gtin_res,
            "mfg_date": mfg_clean,
            "exp_date": exp_clean,
            "lot_number": udi.get("lot_number", ""),
        },
        "dme_waterfall": {
            "hcpcs_code": dme["hcpcs_code"],
            "medicare_allowable_usd": round(allowable, 2),
            "max_dme_buy_price_usd": round(max_dme_buy_usd, 2),
            "max_landed_usa_usd": round(max_landed_usa_usd, 2),
            "implied_two_tier_max_fob_usd": round(implied_max_fob_usd, 2),
            "factory_full_cost_usd": round(factory_cost, 2),
            "two_tier_factory_margin_pct": round(factory_margin_pct * 100.0, 2),
            "direct_dme_fob_usd": round(direct_to_dme_fob_usd, 2),
            "direct_dme_factory_margin_pct": round(direct_to_dme_margin_pct * 100.0, 2),
        },
        "red_cards": red_cards,
        "warnings": warnings,
        "powered_by": "OPC-AI-OS · Dayan Systems (https://dayanqianji.com/)",
    }


def render_cli_report(res: Dict[str, Any]) -> str:
    uv = res["udi_validation"]
    gt = uv["gtin14_check"]
    dw = res["dme_waterfall"]

    lines = [
        "=" * 86,
        "🩺 大衍千机 · 医疗器械 GS1 UDI(GTIN-14) 校验 & 北美 DME 医保扣点倒推表",
        f"   器械品名 : {res['device_name']}",
        "=" * 86,
        f"• 法规商务结论 : {res['verdict']}",
        "-" * 86,
        "【一、FDA 21 CFR 801.20 唯一器械标识 UDI (GS1 GTIN-14 & YYMMDD) 硬核校验】",
        f"  • UDI-DI (01)  : {gt['gtin14']} -> {'✅ Mod-10校验通过' if gt['is_valid'] else '❌ ' + str(gt['error'])}",
        f"  • UDI-PI (11/17): 生产日 {uv['mfg_date']['raw']} ({uv['mfg_date']['iso_date'] or '非法'}) -> 失效日 {uv['exp_date']['raw']} ({uv['exp_date']['iso_date'] or '非法'}) | 批号(10): {uv['lot_number']}",
        "-" * 86,
        f"【二、北美 Medicare HCPCS ({dw['hcpcs_code']}) 报销上限逆向渠道价格瀑布】",
        f"  1. CMS 医保报销封顶参考价 : ${dw['medicare_allowable_usd']:,.2f}",
        f"  2. 扣 DME 终端服务商毛利后 : DME 最高愿付采购价 = ${dw['max_dme_buy_price_usd']:,.2f}",
        f"  3. 扣全美进口总代分销层后 : 总代最高美国到岸价 = ${dw['max_landed_usa_usd']:,.2f} -> 倒推工厂最高 FOB = ${dw['implied_two_tier_max_fob_usd']:,.2f}",
        f"  4. 工厂毛利对撞 (成本 ${dw['factory_full_cost_usd']:.0f}) : 走两级总代毛利 {dw['two_tier_factory_margin_pct']:.1f}%  vs  海外仓直供 DME 毛利 {dw['direct_dme_factory_margin_pct']:.1f}% (FOB ${dw['direct_dme_fob_usd']:,.2f})",
    ]
    if res["red_cards"] or res["warnings"]:
        lines.append("-" * 86)
        lines.append("【三、FDA 扣货拦截与渠道定价预警】")
        for rc in res["red_cards"]:
            lines.append(f"  ❌ [{rc['code']}] {rc['title']}: {rc['message']}")
        for wn in res["warnings"]:
            lines.append(f"  ⚠️  [{wn['code']}] {wn['title']}: {wn['message']}")

    lines.extend(
        [
            "-" * 86,
            "⚖️  合规底线 : 出口美国 II 类医疗器械必须核对 510(k) 批准函适应症范围，并由法规注册经理(RA)复核 GUDID 条码等级(ISO/IEC 15415 >= C级)。",
            FOOTER_SIGN,
            "=" * 86,
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="大衍千机 · 医疗器械 GS1 UDI 校验与北美 DME 医保扣点倒推器 (https://dayanqianji.com/)"
    )
    parser.add_argument("--demo", action="store_true", help="运行家用双水平呼吸机 UDI 错码拦截与 HCPCS 倒推核价演示")
    parser.add_argument("--gtin14", type=str, help="单独校验某一串 14 位 GS1 GTIN-14 编码的 Mod-10 校验位")
    parser.add_argument("--input", type=str, help="读取外部 JSON 测算参数文件")
    parser.add_argument("--json", action="store_true", help="输出结构化 JSON")
    args = parser.parse_args()

    if args.gtin14:
        r = verify_gtin14_mod10(args.gtin14)
        r["powered_by"] = "OPC-AI-OS · Dayan Systems (https://dayanqianji.com/)"
        if args.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            badge = "✅ 合法 GTIN-14" if r["is_valid"] else "❌ 错误 GTIN-14"
            print("=" * 72)
            print(f"{badge} : {r['gtin14']}")
            if r["is_valid"]:
                print(f"第 14 位 Mod-10 校验位核验通过: '{r['actual_check_digit']}' (加权和={r['weighted_sum']})")
            else:
                print(f"原因: {r['error']}")
            print(FOOTER_SIGN)
            print("=" * 72)
        return

    payload = json.loads(json.dumps(DEMO_MED_DME_PAYLOAD))
    if args.input:
        p = pathlib.Path(args.input)
        if not p.is_file():
            print(f"参数文件不存在: {p}", file=sys.stderr)
            sys.exit(1)
        payload = json.loads(p.read_text(encoding="utf-8"))

    res = evaluate_udi_and_dme_pricing(payload)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render_cli_report(res))


if __name__ == "__main__":
    main()
