import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
inv = pd.read_csv("inventory.csv", parse_dates=["date"])
po = pd.read_csv("purchase_orders.csv", parse_dates=["order_date","promised_date","received_date"]).dropna(subset=["received_date"])
inv["stockout"] = inv.lost_units > 0
prod = inv.groupby(["product","supplier"]).agg(stockout_days=("stockout","sum"), lost_units=("lost_units","sum"), demand=("demand","sum"), sold=("sold","sum")).reset_index()
prod["fill_rate_pct"] = (100*prod.sold/prod.demand).round(1)
po["lead_days"] = (po.received_date - po.order_date).dt.days
po["on_time"] = po.received_date <= po.promised_date
sup = po.groupby("supplier").agg(orders=("qty","size"), avg_lead_days=("lead_days","mean"), max_lead_days=("lead_days","max"), on_time_pct=("on_time","mean"))
sup["on_time_pct"] *= 100
sup = sup.join(prod.groupby("supplier")[["stockout_days","lost_units"]].sum()).round(1).sort_values("avg_lead_days", ascending=False)
prod = prod.sort_values("lost_units", ascending=False)
prod.to_csv("stockouts_by_product.csv", index=False); sup.to_csv("supplier_scorecard.csv")
print(prod.to_string(index=False)); print(sup.to_string())
print("fill rate", round(100*inv.sold.sum()/inv.demand.sum(), 1), "lost", inv.lost_units.sum())
fig, (a, b) = plt.subplots(2, 1, figsize=(9, 9))
a.bar(sup.index, sup.avg_lead_days, color="#0ea5e9"); a.axhline(7, color="red", ls="--", label="Promised: 7 days"); a.legend(); a.set_title("Average lead time (days)")
b.bar(sup.index, sup.lost_units, color="#f97316"); b.set_title("Units lost to stock-outs")
fig.suptitle("Supplier performance (simulated data)", fontsize=16); plt.tight_layout(); plt.savefig("supplier_chart.png", dpi=120)
