"""Alder & Rain unit economics. Re-run after changing ASSUMPTIONS: python3 model.py > MODEL_TABLES.md
Every input is labelled: SEEN (copied from a page or the store), SET (our own decision), EST (estimate)."""

A = {
    # Prices (SET: live in the Shopify draft products)
    "price_starter": 89.00, "price_yearkit": 149.00,
    "price_cart1": 29.00, "price_cart2": 52.00, "price_cart4": 89.00,
    # Delivered unit cost incl. goods, logo/box, freight, duty, 3PL pick/pack and postage (EST, see research/04-suppliers.md)
    "cogs_starter_dropship": 44.00,   # AliExpress A1 $36.29 SEEN + shipping $5-10 EST
    "cogs_starter_pl": 24.00,         # private label: midpoint of $20-27 EST
    "cogs_yearkit_pl": 54.00,         # head + 4 cartridges, larger box EST (conservative)
    "cogs_cart1": 15.00, "cogs_cart2": 26.00, "cogs_cart4": 47.00,   # EST, incl. postage
    # Payment processing: Shopify Payments, Basic plan, US online card (SEEN on Shopify pricing; confirm in admin)
    "fee_pct": 0.029, "fee_fixed": 0.30,
    # Returns, defects and chargebacks allowance as a share of revenue (EST; 30-day return promise)
    "returns_pct": 0.05,
    # Order mix for head orders (EST)
    "mix_yearkit": 0.30,
    # Fixed monthly costs (Shopify Basic $39/mo list price, monthly billing: confirm on the store's billing page; apps and domain EST)
    "fixed_monthly": 39 + 15 + 10 + 2,   # Shopify Basic, reviews app, email tool starter tier, domain amortised
}

def fees(p): return p * A["fee_pct"] + A["fee_fixed"]

def unit(price, cogs):
    f = fees(price); r = price * A["returns_pct"]
    cm = price - cogs - f - r
    return dict(price=price, cogs=cogs, fees=f, returns=r, gross=price - cogs, cm=cm,
                be_roas=price / cm if cm > 0 else float("inf"), be_cpa=cm)

def blend(u1, u2, w2):
    return {k: u1[k] * (1 - w2) + u2[k] * w2 for k in ("price", "cogs", "fees", "returns", "gross", "cm")}

def fmt(x): return f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}"

cases = {
    "Dropship test (Starter only)": unit(A["price_starter"], A["cogs_starter_dropship"]),
    "Private label, Starter": unit(A["price_starter"], A["cogs_starter_pl"]),
    "Private label, Year Kit": unit(A["price_yearkit"], A["cogs_yearkit_pl"]),
    "Cartridge single": unit(A["price_cart1"], A["cogs_cart1"]),
    "Cartridge 2-pack": unit(A["price_cart2"], A["cogs_cart2"]),
    "Cartridge 4-pack": unit(A["price_cart4"], A["cogs_cart4"]),
}
b = blend(cases["Private label, Starter"], cases["Private label, Year Kit"], A["mix_yearkit"])
b["be_roas"] = b["price"] / b["cm"]; b["be_cpa"] = b["cm"]
cases[f"Private label, blended head order ({int((1-A['mix_yearkit'])*100)}/{int(A['mix_yearkit']*100)} mix)"] = b

print("## Unit economics per order\n")
print("| Case | Price (AOV) | Delivered COGS | Payment fees | Returns allowance | Gross profit | Contribution before ads | Break-even ROAS | Break-even CPA |")
print("|---|---|---|---|---|---|---|---|---|")
for n, u in cases.items():
    print(f"| {n} | {fmt(u['price'])} | {fmt(u['cogs'])} | {fmt(u['fees'])} | {fmt(u['returns'])} | {fmt(u['gross'])} ({u['gross']/u['price']:.0%}) | {fmt(u['cm'])} ({u['cm']/u['price']:.0%}) | {u['be_roas']:.2f} | {fmt(u['be_cpa'])} |")

print("\n## Profit at 10 / 50 / 100 / 500 orders (one month)\n")
print(f"Fixed costs: {fmt(A['fixed_monthly'])} a month. Each order is one head order. Ad cost uses a blended CPA across every order, organic and paid.\n")
for name, u in [("Dropship test (Starter only)", cases["Dropship test (Starter only)"]),
                ("Private label, blended head order", b)]:
    print(f"### {name}\n")
    print("| Orders | Revenue | COGS | Fees + returns | Gross profit | Contribution before ads | Net @ $0 CPA (all organic) | Net @ $25 CPA | Net @ $45 CPA | Net @ $65 CPA |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for N in (10, 50, 100, 500):
        rev = N * u["price"]; cogs = N * u["cogs"]; fr = N * (u["fees"] + u["returns"])
        cm = N * u["cm"]; fx = A["fixed_monthly"]
        nets = [cm - N * c - fx for c in (0, 25, 45, 65)]
        print(f"| {N} | {fmt(rev)} | {fmt(cogs)} | {fmt(fr)} | {fmt(rev-cogs)} | {fmt(cm)} | " + " | ".join(fmt(x) for x in nets) + " |")
    print()

# Repeat revenue: 12-month value of a Starter customer (EST)
rr = 0.35   # share of Starter buyers who reorder cartridges within 12 months (EST, no data yet)
packs = 1.5 # average refill orders per repeater in year one, 2-pack typical (EST)
cart2 = cases["Cartridge 2-pack"]
ltv_cm = cases["Private label, Starter"]["cm"] + rr * packs * cart2["cm"]
print("## 12-month contribution per Starter customer (private label, EST)\n")
print(f"- First order contribution: {fmt(cases['Private label, Starter']['cm'])}")
print(f"- Refill reorders: {rr:.0%} of buyers x {packs} two-pack orders x {fmt(cart2['cm'])} = {fmt(rr*packs*cart2['cm'])}")
print(f"- **12-month contribution: {fmt(ltv_cm)}.** That is the most you could pay to acquire a Starter buyer and break even within a year. Do not use it for day-one bidding until real reorder data exists.")
