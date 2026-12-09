#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for Dayan Qianji Batch-01 Five Zero-Dependency Industry Calculators & Compliance Checkers.
Run: python3 -m unittest discover -s tests -v
"""

import json
import pathlib
import subprocess
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.industry import (  # noqa: E402
    cis_export_doc_checker,
    ev_station_tco_calc,
    gb7718_oem_quote_guard,
    gjb_kit_shortage_audit,
    liquid_cooling_uqd_calc,
    med_udi_fda510k_check,
    peptide_spps_yield_calc,
    pool_pump_filter_roi_calc,
    semi_fab_coa_yield_calc,
    ship_cii_drydock_calc,
    transformer_bom_quote_guard,
    vet_dose_compliance_check,
)

EXPECTED_FOOTER = "OPC-AI-OS · MIT Open Source | Dayan Systems (https://dayanqianji.com/)"


class TestBatch01IndustryCalculators(unittest.TestCase):
    def test_01_ev_station_tco_math_and_critical_demand(self):
        # 2500 kVA * 28 = 70,000/month; critical demand = 70,000 / 38 = 1842.11 kW
        res_demand_win = ev_station_tco_calc.calculate_ev_station_tco(ev_station_tco_calc.DEMO_SCENARIO)
        grid = res_demand_win["grid_two_part_comparison"]
        self.assertAlmostEqual(grid["critical_demand_kw"], 1842.11, places=2)
        self.assertEqual(grid["recommended_billing"], "按实际最大需量计费")
        self.assertAlmostEqual(grid["annual_basic_fee_saving_yuan"], 178800.0, places=2)
        self.assertEqual(res_demand_win["decision"]["risk_level"], "GREEN")
        self.assertLess(res_demand_win["economics"]["static_payback_months"], 36.0)

        # When concurrent kw exceeds critical point (e.g. 2100 kW > 1842.11 kW), capacity tariff wins
        high_load = dict(ev_station_tco_calc.DEMO_SCENARIO, max_concurrent_kw=2100.0, contracted_demand_kw=2100.0)
        res_cap_win = ev_station_tco_calc.calculate_ev_station_tco(high_load)
        self.assertEqual(res_cap_win["grid_two_part_comparison"]["recommended_billing"], "按变压器容量计费")

        # Overrun > 105% contracted demand triggers double penalty alert and RED when volume is low
        low_vol_overrun = dict(
            ev_station_tco_calc.DEMO_SCENARIO,
            daily_kwh=6500.0,
            contracted_demand_kw=1200.0,
            max_concurrent_kw=1400.0,
        )
        res_red = ev_station_tco_calc.calculate_ev_station_tco(low_vol_overrun)
        self.assertGreater(res_red["grid_two_part_comparison"]["overrun_penalty_kw"], 0.0)
        self.assertEqual(res_red["decision"]["risk_level"], "RED")

    def test_02_vet_bsa_formula_and_human_drug_red_cards(self):
        # Dog 10 kg => W_g = 10000 => 10.1 * (10000**(2/3)) / 10000 = 0.4688 m²
        bsa_dog_10 = vet_dose_compliance_check.calc_bsa_m2("dog", 10.0)
        self.assertAlmostEqual(bsa_dog_10, 10.1 * (10000.0 ** (2.0 / 3.0)) / 10000.0, places=6)
        self.assertAlmostEqual(bsa_dog_10, 0.4688, places=4)

        # Cat 4 kg => W_g = 4000 => 10.0 * (4000**(2/3)) / 10000 = 0.2520 m²
        bsa_cat_4 = vet_dose_compliance_check.calc_bsa_m2("cat", 4.0)
        self.assertAlmostEqual(bsa_cat_4, 0.2520, places=4)

        batch = vet_dose_compliance_check.evaluate_batch(vet_dose_compliance_check.DEMO_PRESCRIPTIONS)
        self.assertEqual(batch["summary"]["total_prescriptions"], 3)
        # RX-01: Cat + acetaminophen + human drug without consent => RED
        r1 = batch["results"][0]
        self.assertEqual(r1["status"], "RED")
        codes_1 = {c["code"] for c in r1["red_cards"]}
        self.assertIn("CAT_ACETAMINOPHEN_LETHAL", codes_1)
        self.assertIn("HUMAN_DRUG_COMPLIANCE_RED_CARD", codes_1)

        # RX-02: Compliant vet drug 兽药字220152512 => GREEN
        r2 = batch["results"][1]
        self.assertEqual(r2["status"], "GREEN")

        # RX-03: Human drug in urgent list WITHOUT vet signed consent => RED
        r3 = batch["results"][2]
        self.assertEqual(r3["status"], "RED")
        self.assertIn("HUMAN_DRUG_COMPLIANCE_RED_CARD", {c["code"] for c in r3["red_cards"]})

    def test_03_gjb_kit_shortage_and_airgap_vram_sizing(self):
        rep = gjb_kit_shortage_audit.audit_gjb_kit_and_airgap(gjb_kit_shortage_audit.DEMO_GJB_WORKLOAD)
        self.assertEqual(rep["overall_status"], "RED")
        self.assertGreaterEqual(len(rep["red_cards"]), 1)
        self.assertEqual(rep["red_cards"][0]["code"], "EXPIRED_SPECIAL_VENDOR_CERT")

        # Verify shortage detection on first part and full kit on second part
        p1, p2 = rep["parts"][0], rep["parts"][1]
        self.assertFalse(p1["is_kitted"])
        self.assertIn("OP20", p1["first_shortage_bottleneck"])
        self.assertTrue(p2["is_kitted"])

        # Verify 32B & 70B VRAM calculation (FP16 > INT4, 70B > 32B)
        s32 = rep["airgap_llm_sizing"]["32B"]
        s70 = rep["airgap_llm_sizing"]["70B"]
        self.assertGreater(s32["total_vram_fp16_gb"], s32["total_vram_int4_gb"])
        self.assertGreater(s70["total_vram_int4_gb"], s32["total_vram_int4_gb"])
        self.assertGreater(s70["kv_cache_fp16_gb"], s32["kv_cache_fp16_gb"])

    def test_04_gb7718_antitroll_and_cooking_yield_tiers(self):
        rep = gb7718_oem_quote_guard.evaluate_oem_guard(gb7718_oem_quote_guard.DEMO_OEM_PAYLOAD)
        self.assertEqual(rep["status"], "RED")
        codes = {rf["code"] for rf in rep["label_audit"]["red_flags"]}
        self.assertIn("GB7718_2025_ZERO_ADDITIVE_BAN", codes)
        self.assertIn("EXTREME_OR_SPECIAL_SUPPLY_CLAIM", codes)
        self.assertIn("MEDICAL_EFFICACY_CLAIM", codes)
        self.assertIn("ALLERGEN_OMISSION_RED_CARD", codes)
        self.assertIn("NET_WEIGHT_FONT_HEIGHT_VIOLATION", codes)

        # Verify cooking yield amplification: 18.80 / 0.82 = 22.9268 -> 22.93, and tier monotonicity 500kg > 2T > 10T
        pricing = rep["oem_tier_pricing"]
        self.assertAlmostEqual(pricing["cooked_paste_cost_per_kg"], round(18.80 / 0.82, 2), places=2)
        t500 = pricing["tiers"]["500kg"]["taxed_breakeven_yuan_per_kg"]
        t2t = pricing["tiers"]["2T"]["taxed_breakeven_yuan_per_kg"]
        t10t = pricing["tiers"]["10T"]["taxed_breakeven_yuan_per_kg"]
        self.assertGreater(t500, t2t)
        self.assertGreater(t2t, t10t)

    def test_05_cis_vin_mod11_and_smgs_cross_check(self):
        # Standard mod-11 check digit verification (including '1', 'X', forbidden 'O', wrong check digit)
        v_ok_1 = cis_export_doc_checker.verify_vin_mod11("LGXC66C41R0125893")
        self.assertTrue(v_ok_1["is_valid"])
        self.assertEqual(v_ok_1["expected_check_digit"], "1")

        v_ok_x = cis_export_doc_checker.verify_vin_mod11("LZZ5CLNBXRN208427")
        self.assertTrue(v_ok_x["is_valid"])
        self.assertEqual(v_ok_x["expected_check_digit"], "X")

        v_bad_digit = cis_export_doc_checker.verify_vin_mod11("LZZ5CLNB0RN208427")
        self.assertFalse(v_bad_digit["is_valid"])
        self.assertEqual(v_bad_digit["expected_check_digit"], "X")

        v_forbidden_ioq = cis_export_doc_checker.verify_vin_mod11("LGXC66C41RO125893")
        self.assertFalse(v_forbidden_ioq["is_valid"])
        self.assertIn("禁用混淆字符", v_forbidden_ioq["error"])

        # Cross-document check on demo shipment catches VIN typo and 120kg SMGS weight mismatch
        rep = cis_export_doc_checker.cross_check_cis_documents(cis_export_doc_checker.DEMO_SHIPMENT_DOCS)
        self.assertEqual(rep["status"], "RED")
        disc_codes = {d["code"] for d in rep["red_discrepancies"]}
        self.assertIn("INVALID_VIN_CHECK_DIGIT", disc_codes)
        self.assertIn("VIN_CROSS_DOC_MISMATCH", disc_codes)
        self.assertIn("GROSS_WEIGHT_MISMATCH", disc_codes)

        # Clean shipment passes GREEN
        clean_bundle = json.loads(json.dumps(cis_export_doc_checker.DEMO_SHIPMENT_DOCS))
        clean_bundle["smgs_waybill"]["vins"] = ["LGXC66C41R0125893", "LZZ5CLNBXRN208427"]
        clean_bundle["smgs_waybill"]["gross_weight_kg"] = 11260.0
        clean_rep = cis_export_doc_checker.cross_check_cis_documents(clean_bundle)
        self.assertEqual(clean_rep["status"], "GREEN")

    def test_06_all_cli_scripts_demo_and_json_modes(self):
        industry_dir = REPO_ROOT / "scripts" / "industry"
        script_paths = sorted(
            p for p in industry_dir.glob("*.py") if p.name != "__init__.py"
        )
        self.assertGreaterEqual(len(script_paths), 12)
        for spath in script_paths:
            sname = spath.name
            with self.subTest(script=sname, mode="demo-text"):
                proc_txt = subprocess.run(
                    [sys.executable, str(spath), "--demo"],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                self.assertIn(EXPECTED_FOOTER, proc_txt.stdout)

            with self.subTest(script=sname, mode="demo-json"):
                proc_json = subprocess.run(
                    [sys.executable, str(spath), "--demo", "--json"],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                parsed = json.loads(proc_json.stdout)
                self.assertIn("dayanqianji.com", parsed["powered_by"])
                self.assertIn("OPC-AI-OS", parsed["powered_by"])

    def test_07_liquid_cooling_uqd_and_dew_point(self):
        # Demo has ambient 27C / 75% RH => dew point ~22.25C > inlet 22.0C => RED condensation card
        rep = liquid_cooling_uqd_calc.calculate_liquid_cooling_uqd(liquid_cooling_uqd_calc.DEMO_LC_SCENARIO)
        self.assertEqual(rep["status"], "RED")
        rc_codes = {r["code"] for r in rep["red_cards"]}
        self.assertIn("CONDENSATION_DEW_POINT_RED_CARD", rc_codes)
        self.assertIn("UQD_PRESSURE_DROP_EXCEEDED", rc_codes)

        # Verify PG0 vs PG25 vs PG35 flow increases as Cp*rho decreases (using UQD06 Cv=4.0)
        p0 = dict(liquid_cooling_uqd_calc.DEMO_LC_SCENARIO, pg_concentration_pct=0, supply_inlet_temp_c=28.0, uqd_cv_per_pair=4.0)
        p35 = dict(p0, pg_concentration_pct=35)
        r0 = liquid_cooling_uqd_calc.calculate_liquid_cooling_uqd(p0)
        r35 = liquid_cooling_uqd_calc.calculate_liquid_cooling_uqd(p35)
        self.assertEqual(r0["status"], "GREEN")
        self.assertGreater(r35["hydraulics_and_thermal"]["rack_flow_lpm"], r0["hydraulics_and_thermal"]["rack_flow_lpm"])

    def test_08_pool_pump_roi_and_spa_filter_crossref(self):
        rep = pool_pump_filter_roi_calc.evaluate_pool_and_spa(pool_pump_filter_roi_calc.DEMO_POOL_PAYLOAD)
        pe = rep["inverter_pump_economics"]
        self.assertGreater(pe["energy_saving_pct"], 65.0)
        self.assertLess(pe["homeowner_payback_months"], 15.0)
        self.assertGreater(rep["spa_filter_audit"]["channel_gross_margin_pct"], 50.0)

        # Demo sample intentionally has length overshoot, SAE thread mismatch & pleat shortfall => RED
        self.assertEqual(rep["status"], "RED")
        codes = {c["code"] for c in rep["spa_filter_audit"]["red_cards"]}
        self.assertIn("FILTER_LENGTH_TOLERANCE_EXCEEDED", codes)
        self.assertIn("FILTER_ENDCAP_THREAD_MISMATCH", codes)
        self.assertIn("FILTER_AREA_SHORTFALL", codes)

        # Fix sample dimensions, thread, and full 245 pleats => GREEN
        clean_payload = json.loads(json.dumps(pool_pump_filter_roi_calc.DEMO_POOL_PAYLOAD))
        clean_payload["spa_filter_check"]["factory_sample"]["length_inch"] = 13.3125
        clean_payload["spa_filter_check"]["factory_sample"]["bottom_end_cap"] = "Open 2-1/8 inch"
        clean_payload["spa_filter_check"]["factory_sample"]["pleat_count"] = 245
        clean_rep = pool_pump_filter_roi_calc.evaluate_pool_and_spa(clean_payload)
        self.assertEqual(clean_rep["status"], "GREEN")

    def test_09_transformer_toc_and_iec60076_reject(self):
        # Demo has measured_p0 = 2.82 vs guaranteed 2.40 (+17.5% > +15% IEC component limit) => RED
        rep = transformer_bom_quote_guard.evaluate_transformer_bid(transformer_bom_quote_guard.DEMO_TRANSFORMER_BID)
        self.assertEqual(rep["status"], "RED")
        codes = {c["code"] for c in rep["red_cards"]}
        self.assertIn("IEC60076_COMPONENT_LOSS_REJECT", codes)
        self.assertGreater(rep["bom_and_quote"]["lme_unhedged_erosion_usd"], 1500.0)
        self.assertGreater(rep["toc_and_iec_audit"]["loss_penalty_usd"], 7000.0)

        # Compliant design with spot copper matched => GREEN
        clean_bid = dict(
            transformer_bom_quote_guard.DEMO_TRANSFORMER_BID,
            spot_lme_metal_usd_per_ton=9200.0,
            measured_p0_kw=2.35,
            measured_pk_kw=18.20,
        )
        clean_rep = transformer_bom_quote_guard.evaluate_transformer_bid(clean_bid)
        self.assertEqual(clean_rep["status"], "GREEN")
        self.assertEqual(clean_rep["toc_and_iec_audit"]["loss_penalty_usd"], 0.0)

    def test_10_peptide_spps_exponential_yield_and_tiers(self):
        rep = peptide_spps_yield_calc.calculate_peptide_spps_economics(peptide_spps_yield_calc.DEMO_PEPTIDE_PROJECT)
        yw = rep["yield_waterfall"]
        # 0.982 ** 30 * 0.86 * 0.50 = 0.5800 * 0.43 = 24.94%
        self.assertAlmostEqual(yw["chain_assembly_yield_pct"], (0.982 ** 30) * 100.0, places=2)
        self.assertAlmostEqual(yw["overall_molar_yield_pct"], (0.982 ** 30) * 0.86 * 0.50 * 100.0, places=2)

        # Unit price $/g must decrease significantly with scale: 10g > 100g > 1kg
        tq = rep["tier_quotes"]
        self.assertGreater(tq["10g_discovery"]["target_quote_per_g_usd"], tq["100g_tox_cmc"]["target_quote_per_g_usd"])
        self.assertGreater(tq["100g_tox_cmc"]["target_quote_per_g_usd"], tq["1kg_gmp_pilot"]["target_quote_per_g_usd"])

        # Poor coupling yield (e.g. 0.950 ** 30 = 21.4% chain -> <10% overall) triggers RED collapse card
        bad = dict(peptide_spps_yield_calc.DEMO_PEPTIDE_PROJECT, avg_step_yield=0.950)
        bad_rep = peptide_spps_yield_calc.calculate_peptide_spps_economics(bad)
        self.assertEqual(bad_rep["status"], "RED")
        self.assertIn("SPPS_EXPONENTIAL_YIELD_COLLAPSE", {c["code"] for c in bad_rep["red_cards"]})

    def test_11_ship_imo_cii_and_drydock_vo(self):
        rep = ship_cii_drydock_calc.evaluate_ship_cii_and_drydock(ship_cii_drydock_calc.DEMO_SHIP_DRYDOCK)
        cii = rep["imo_cii_audit"]
        self.assertIn(cii["cii_rating"], {"A", "B", "C", "D", "E"})
        dd = rep["drydock_vo_settlement"]
        # Verify steel formula: 6.2*2.1*18*7.85/1000 + 2.4*1.5*22*7.85/1000 = 1.8397 + 0.6217 = 2.461 t
        self.assertAlmostEqual(dd["total_net_steel_tonnes"], 2.461, places=3)
        self.assertGreater(dd["total_billed_steel_tonnes"], dd["total_net_steel_tonnes"])
        self.assertGreater(dd["prevented_underquote_loss_usd"], 5000.0)

        # High HFO burn on short distance triggers Rating E => RED
        heavy_burn = json.loads(json.dumps(ship_cii_drydock_calc.DEMO_SHIP_DRYDOCK))
        heavy_burn["cii_input"]["fuel_consumption_tonnes"] = {"HFO": 9200.0}
        red_rep = ship_cii_drydock_calc.evaluate_ship_cii_and_drydock(heavy_burn)
        self.assertEqual(red_rep["imo_cii_audit"]["cii_rating"], "E")
        self.assertEqual(red_rep["status"], "RED")

    def test_12_semi_fab_coa_ppb_and_chipping_yield(self):
        # Demo has Cu=14.5 > 10.0 ppb and Na=28.6 > 25.0 ppb => RED lock
        rep = semi_fab_coa_yield_calc.evaluate_semi_coa_and_yield(semi_fab_coa_yield_calc.DEMO_SEMI_LOT)
        self.assertEqual(rep["status"], "RED")
        codes = {r["code"] for r in rep["red_cards"]}
        self.assertIn("COA_METAL_CU_EXCEEDED", codes)
        self.assertIn("COA_METAL_NA_EXCEEDED", codes)

        yc = rep["yield_costing"]
        self.assertAlmostEqual(yc["rolled_throughput_yield_pct"], 0.96 * 0.82 * 0.94 * 100.0, places=2)
        self.assertGreater(yc["true_good_breakeven_usd"], yc["naive_zero_scrap_cost_usd"] + 400.0)

        # Ultra-clean CoA passes GREEN
        clean_lot = json.loads(json.dumps(semi_fab_coa_yield_calc.DEMO_SEMI_LOT))
        clean_lot["coa_trace_metals_ppb"]["measured_ppb"] = {"Fe": 12.0, "Cu": 2.1, "Ni": 3.0, "Na": 5.5, "K": 4.0, "Cr": 2.0}
        clean_rep = semi_fab_coa_yield_calc.evaluate_semi_coa_and_yield(clean_lot)
        self.assertEqual(clean_rep["status"], "GREEN")

    def test_13_med_udi_gtin14_mod10_and_dme_waterfall(self):
        # Valid GTIN-14 check digits ('7' and '0') vs invalid ('9')
        g_ok7 = med_udi_fda510k_check.verify_gtin14_mod10("10857674002017")
        self.assertTrue(g_ok7["is_valid"])
        self.assertEqual(g_ok7["expected_check_digit"], "7")

        g_ok0 = med_udi_fda510k_check.verify_gtin14_mod10("10857674002710")
        self.assertTrue(g_ok0["is_valid"])
        self.assertEqual(g_ok0["expected_check_digit"], "0")

        g_bad = med_udi_fda510k_check.verify_gtin14_mod10("10857674002019")
        self.assertFalse(g_bad["is_valid"])

        # GS1 YYMMDD date check (including DD='00' last day of month and invalid Feb 30)
        self.assertTrue(med_udi_fda510k_check.parse_gs1_yymmdd("280200")["is_valid"])
        self.assertFalse(med_udi_fda510k_check.parse_gs1_yymmdd("260230")["is_valid"])

        # Demo has wrong GTIN check digit => RED; direct DME margin > two-tier distributor margin
        rep = med_udi_fda510k_check.evaluate_udi_and_dme_pricing(med_udi_fda510k_check.DEMO_MED_DME_PAYLOAD)
        self.assertEqual(rep["status"], "RED")
        dw = rep["dme_waterfall"]
        self.assertGreater(dw["direct_dme_factory_margin_pct"], dw["two_tier_factory_margin_pct"])


if __name__ == "__main__":
    unittest.main()
