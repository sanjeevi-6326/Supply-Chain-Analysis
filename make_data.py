"""Simulate 6 months of daily inventory and purchase orders for 8 products."""
import random, pandas as pd
random.seed(8)
suppliers = {"Alpha": (5, 1), "Bharat": (7, 2), "Coastal": (12, 4), "Delta": (6, 1)}  # typical lead days, variation
products = [(f"P{i}", list(suppliers)[(i-1) % 4], random.randint(8, 20)) for i in range(1, 9)]
days = pd.date_range("2026-06-01", "2026-11-30")
inv, pos = [], []
for prod, sup, demand in products:
    stock, open_po = demand*15, None
    for day in days:
        if open_po and day >= open_po[1]:
            stock += open_po[0]; open_po = None
        want = max(0, round(random.gauss(demand, demand*.25)))
        sold = min(stock, want); stock -= sold
        inv.append((day.date(), prod, sup, want, sold, want-sold, stock))
        if open_po is None and stock <= demand*8:
            typical, var = suppliers[sup]
            lead = max(2, round(random.gauss(typical, var)))
            qty = demand*20; arrive = day + pd.Timedelta(days=lead)
            open_po = (qty, arrive)
            pos.append((prod, sup, day.date(), (day+pd.Timedelta(days=7)).date(), arrive.date() if arrive <= days[-1] else "", qty))
pd.DataFrame(inv, columns=["date","product","supplier","demand","sold","lost_units","closing_stock"]).to_csv("inventory.csv", index=False)
pd.DataFrame(pos, columns=["product","supplier","order_date","promised_date","received_date","qty"]).to_csv("purchase_orders.csv", index=False)
