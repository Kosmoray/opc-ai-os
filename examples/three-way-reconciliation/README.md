# Three-Way Order-to-Cash Reconciliation Example / 销售三单自动核销算例（订单 × 发货 × 银行回款）

Maintained by **Chengdu Dayan Qianji Technology Co., Ltd. (成都大衍千机科技有限公司 / 49Grid)**  
Product reference: [三单核销盒 / Three-Way Reconciliation Box](https://dayanqianji.com/products/recon-box/) · [Dayan Qianji](https://dayanqianji.com/) · [49Grid](https://49grid.com/)  
License: **MIT**

---

## English Overview

B2B manufacturers and distributors routinely struggle when sales orders, shipment receipts, and bank statements fail to match one-to-one. Common real-world failure modes include:

1. **Batch payment across multiple orders** (one bank transfer covers 2+ signed shipments).
2. **Bank transfer fee deduction** (e.g., ¥3.50 deducted in transit; fee must be booked separately rather than silently reducing revenue).
3. **Same-amount cross-customer collision** (two customers owe the exact same amount; matching by amount alone causes silent misallocation).
4. **Duplicate statement import & amount conflict** (re-importing the same `txn_id` must be idempotent; same `txn_id` with a 1-cent difference must raise a hard conflict).
5. **Multi-combination ambiguity** (when a single transfer could mathematically match more than one valid subset of open orders without explicit remittance reference, the engine **must never auto-clear** and must route to human review).

### Quick Start

```bash
python3 reconcile.py --sample sample_data.json
pytest -v test_reconcile.py
```

---

## 中文说明

制造、分销与企服企业在月末核销销售应收时，最常卡在「银行实收 ≠ 单张销售订单金额」。本开源算例使用完全合成的脱敏样本，演示**确定性程序算账 + 证据链门控**如何处理 5 类典型财务核销边界：

1. **多单合并打款**：一笔银行流水同时核销多张已签收订单，逐单列明分配金额。
2. **银行扣手续费**：如应收 ¥49,000、实收 ¥48,996.50（差额 ¥3.50），必须核验手续费回单并单列费用，不冲减已收款。
3. **同额跨客户错配拦截**：两家客户欠款金额完全一致时，若流水未提供付款人对应凭证或订单号，系统禁止按金额盲配。
4. **重复导入防翻倍与冲突检测**：同一流水号重复导入自动幂等跳过；同一流水号金额相差 1 分立即报冲突阻断。
5. **多组合歧义强制转人工**：当一笔无备注回款存在多种合法订单凑数解时，严格拒绝自动放行，全部转人工补证复核。

- 所有金额均采用整数「分（cents）」计算，杜绝浮点舍入误差，并强制校验守恒等式：`已分配实收 + 待人工复核实收 == 银行实际到账`。
- 如需在企业内部落地完整的财务三单核销系统（4 周交钥匙交付，支持金蝶/用友导表，不换现有账套），详见大衍千机官网产品页：[三单核销盒（¥29,800 / 4 周）](https://dayanqianji.com/products/recon-box/)。
