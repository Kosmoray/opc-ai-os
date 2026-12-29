# Batch quote check | 非标核价盒公开算例

A setup fee belongs to the batch. Reduce the order from 120 valves to 15 and the same CNY 1,200 setup fee rises from CNY 10 to CNY 80 per valve. At CNY 495 each, the smaller order falls CNY 139.35 short of covering production and payment costs.

Run the two quantities locally or [try the interactive quote check in Chinese](https://dayanqianji.com/products/quote-guard/?utm_source=github&utm_medium=repo&utm_campaign=quote#sim-s02). The example uses only the Python standard library and makes no network requests.

把整批调机费按件分摊。120 件变成 15 件，每件分摊的调机费从 10 元增加到 80 元。单价仍报 495 元，扣掉生产和账期成本，这单还差 139.35 元才能保本。

可以离线重算，也可以[打开非标核价盒，改数量和账期](https://dayanqianji.com/products/quote-guard/?utm_source=github&utm_medium=repo&utm_campaign=quote#sim-s02)。这个算例只用 Python 标准库，运行时不联网。

From the repository root, run the following commands with Python 3.9 or later.
在仓库根目录打开终端，用 Python 3.9 或更新版本运行以下命令。

```sh
cd examples/valve-quote
python3 -B quote.py --qty 15 120 --price 495
python3 -B -m unittest -v
```

| Quantity 件数 | Setup/unit 调机费分摊 | Balance 整单余量 | Balance rate 余量率 | Target/unit 目标单价 |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 80.00 | −139.35 | −1.88% | 618.30 |
| 120 | 10.00 | 7,285.20 | 12.26% | 530.58 |

## Inputs | 试算条件
DN80 球阀，每件材料费 260 元，损耗加计 4%，加工费 115 元，耐腐蚀密封 28 元。调机费每批 1,200 元。90 天承兑按销售额的 2.2% 计入账期成本。

Each valve uses CNY 260 of material with a 4% loss allowance, CNY 115 of machining and CNY 28 for the seal. Setup costs CNY 1,200 per batch. The 90-day payment term costs 2.2% of sales in this example.

## Calculation | 核算方法
整单余量 = 销售额 − 生产成本 − 账期成本。目标单价 = 整批生产成本 ÷ 件数 ÷（1 − 18% − 2.2%），向上取到分。
The balance subtracts production and payment-term costs from sales. The unit price for an 18% balance is production cost divided by quantity and by 0.798, rounded up to the nearest cent.

低于 12% 由报价负责人复核，达到 12% 但不足 18% 由核价员复核。达到 18% 还需核对其他交易条件。
Below 12%, the quote owner reviews the order. At 12% to under 18%, a pricing specialist reviews it. At 18% or above, check the remaining commercial terms.

## Compare | 结果对照
At 120 units the balance is CNY 7,285.20, or 12.26%. The unit price needs to reach CNY 530.58 to meet the 18% target.
120 件余 7,285.20 元，余量率 12.26%。每件报到 530.58 元，才达到示例的 18% 目标。
