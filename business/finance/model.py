"""Enerzen unit economics: keepsake jewellery (round 3). Re-run after changing ASSUMPTIONS: python3 model.py > MODEL_TABLES.md
Every input is labelled: SEEN (copied from a page or the store), SET (our own decision), EST (estimate).
Supplier costs come from research/r3-02-suppliers.md, where every price is "reported" or "estimate"; nothing has been seen on a supplier page."""

A = {
    # Prices (SET: live in the Shopify draft products)
    "price_hw_silver": 79.00, "price_hw_vermeil": 99.00,
    "price_bf_silver": 74.00, "price_bf_vermeil": 94.00,   # average of the 1-2 flower and 3-4 flower variants
    # Delivered per-order cost: piece + engraving + gift box/card + DDP shipping + duty (EST, China per-order route, midpoints of r3-02 ranges)
    "cogs_hw_silver": 25.00,    # $18-31 EST
    "cogs_hw_vermeil": 33.00,   # $25-40 EST
    "cogs_bf_silver": 26.00,    # $18-34 EST
    "cogs_bf_vermeil": 34.00,   # $25-43 EST
    # Proof preparation (image clean-up, mock-up, email) per order (EST: $1-2 with a virtual assistant)
    "proof_cost": 1.50,
    # Payment processing: Shopify Payments, Basic plan, US online card (SEEN on Shopify pricing earlier; confirm in admin)
    "fee_pct": 0.029, "fee_fixed": 0.30,
    # Remakes, defects, lost parcels and chargebacks as a share of revenue (EST; personalised pieces are final sale)
    "returns_pct": 0.04,
    # Order mix (EST, no data yet)
    "mix": {"hw_silver": 0.50, "hw_vermeil": 0.25, "bf_silver": 0.15, "bf_vermeil": 0.10},
    # Fixed monthly: Shopify Basic $39 (list price; confirm on billing page), free uploader app, email tool starter ~$10, domain ~$2 (EST)
    "fixed_monthly": 39 + 0 + 10 + 2,
}

def fees(p): return p * A["fee_pct"] + A["fee_fixed"]

def unit(price, cogs):
    cogs = cogs + A["proof_cost"]
    f = fees(price); r = price * A["returns_pct"]
    cm = price - cogs - f - r
    return dict(price=price, cogs=cogs, fees=f, returns=r, gross=price - cogs, cm=cm,
                be_roas=price / cm if cm > 0 else float("inf"), be_cpa=cm)

def fmt(x): return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"

cases = {
    "Handwriting, sterling silver": unit(A["price_hw_silver"], A["cogs_hw_silver"]),
    "Handwriting, gold vermeil": unit(A["price_hw_vermeil"], A["cogs_hw_vermeil"]),
    "Birth Flower, sterling silver": unit(A["price_bf_silver"], A["cogs_bf_silver"]),
    "Birth Flower, gold vermeil": unit(A["price_bf_vermeil"], A["cogs_bf_vermeil"]),
}
keys = dict(zip(A["mix"], cases))
b = {k: sum(A["mix"][m] * cases[keys[m]][k] for m in A["mix"]) for k in ("price", "cogs", "fees", "returns", "gross", "cm")}
b["be_roas"] = b["price"] / b["cm"]; b["be_cpa"] = b["cm"]
cases["Blended order (50/25/15/10 mix)"] = b

print("## Unit economics per order\n")
print("Delivered cost includes $%.2f of proof preparation.\n" % A["proof_cost"])
print("| Case | Price (AOV) | Delivered cost | Payment fees | Remake/loss allowance | Gross profit | Contribution before ads | Break-even ROAS | Break-even CPA |")
print("|---|---|---|---|---|---|---|---|---|")
for n, u in cases.items():
    print(f"| {n} | {fmt(u['price'])} | {fmt(u['cogs'])} | {fmt(u['fees'])} | {fmt(u['returns'])} | {fmt(u['gross'])} ({u['gross']/u['price']:.0%}) | {fmt(u['cm'])} ({u['cm']/u['price']:.0%}) | {u['be_roas']:.2f} | {fmt(u['be_cpa'])} |")

print("\n## Profit at 10 / 50 / 100 / 500 orders (one month, blended order)\n")
print(f"Fixed costs: {fmt(A['fixed_monthly'])} a month. Ad cost uses a blended CPA across every order, organic and paid.\n")
print("| Orders | Revenue | Delivered cost | Fees + remakes | Gross profit | Contribution before ads | Net @ $0 CPA (all organic) | Net @ $20 CPA | Net @ $35 CPA | Net @ $50 CPA |")
print("|---|---|---|---|---|---|---|---|---|---|")
for N in (10, 50, 100, 500):
    u = b; rev = N * u["price"]; cogs = N * u["cogs"]; fr = N * (u["fees"] + u["returns"])
    cm = N * u["cm"]; fx = A["fixed_monthly"]
    nets = [cm - N * c - fx for c in (0, 20, 35, 50)]
    print(f"| {N} | {fmt(rev)} | {fmt(cogs)} | {fmt(fr)} | {fmt(rev-cogs)} | {fmt(cm)} | " + " | ".join(fmt(x) for x in nets) + " |")

print("\n## Gift repeat (EST)\n")
rr = 0.20; aov2 = b["cm"]
print(f"Keepsake buyers often come back for another occasion (Mother's Day, a birthday, a loss). Assume {rr:.0%} buy a second piece within 12 months (EST, no data yet).")
print(f"- **12-month contribution per customer: {fmt(b['cm'] * (1 + rr))}.** Use it as a ceiling, not for day-one bidding.")
