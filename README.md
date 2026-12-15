# Supply Chain Analysis: Stock-outs and Slow Suppliers

**Bottom line:** fix the Coastal supplier first. It caused 645 of 698 lost units (92%), with an average lead time of 11.2 days against 7 promised.

![Suppliers](supplier_chart.png)

## Supplier scorecard
| Supplier | Avg lead days | Longest | On time | Lost units |
|---|---|---|---|---|
| Coastal | 11.2 | 21 | 28.6% | 645 |
| Bharat | 6.7 | 9 | 66.7% | 53 |
| Delta | 5.7 | 8 | 88.9% | 0 |
| Alpha | 5.4 | 7 | 100% | 0 |

## Stock-outs
P3 (35 days, 440 units) and P7 (25 days, 205 units), both from Coastal, are the main problem. Overall fill rate is 96%.

## Recommendations
1. Raise the reorder point for P3 and P7 from 8 days of demand to at least 14, then review.
2. Discuss delivery dates with Coastal and consider a backup supplier.
3. Review on-time percentage every month, including Bharat.

## Method and choices
A stock-out day is a day when demand was more than available stock. Lead time is order date to received date. Orders not yet received are excluded from the supplier averages, which can make a slow supplier look better.

## Limitations
The data is simulated. Costs of holding extra stock are not included, and the new reorder point is not tested.

## What I would do differently next time
Simulate different reorder points and compare lost sales with holding cost.

## Run
`python make_data.py && python analyse.py`
