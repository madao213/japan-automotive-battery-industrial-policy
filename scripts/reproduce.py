"""Reproduce selected calculations from the 2026 automotive battery study."""
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)


def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


sne = {}
for row in read('sne_market_inputs.csv'):
    year, market = int(row['year']), row['market']
    total = float(row['top10_installations_gwh']) / (float(row['top10_share_pct']) / 100)
    sne[year, market] = (total, float(row['panasonic_gwh']))

shares = {}
market_rows = []
for year in sorted({year for year, market in sne}):
    global_total, global_pana = sne[year, 'global']
    non_total, non_pana = sne[year, 'non_china']
    for market, total, pana in [('global', global_total, global_pana),
                               ('china', global_total - non_total, global_pana - non_pana),
                               ('non_china', non_total, non_pana)]:
        assert total > 0 and 0 <= pana <= total
        weight, share = total / global_total, pana / total
        shares[year, market] = (weight, share)
        market_rows.append(dict(year=year, market=market, estimated_market_gwh=round(total, 6),
                                panasonic_gwh=round(pana, 6), market_weight_pct=round(weight*100, 6),
                                panasonic_share_pct=round(share*100, 6)))
write('panasonic_reconstructed_markets.csv', market_rows)

components = []
for market in ('china', 'non_china'):
    w0, s0 = shares[2021, market]
    w1, s1 = shares[2023, market]
    composition = (s0+s1)/2 * (w1-w0) * 100
    within = (w0+w1)/2 * (s1-s0) * 100
    components.append((market, composition, within))
comp = sum(x[1] for x in components)
within = sum(x[2] for x in components)
change = (shares[2023, 'global'][1]-shares[2021, 'global'][1])*100
assert math.isclose(comp+within, change, abs_tol=1e-10)
assert round(within/change*100) == 83
write('panasonic_decomposition.csv', [dict(market=m, composition_pp=round(c, 6), within_market_pp=round(w, 6), total_pp=round(c+w, 6)) for m,c,w in components+[('total',comp,within)]])

util = read('equipment_utilization.csv')
nb = sum(int(r['battery_projects']) for r in util)
nv = sum(int(r['environmentally_friendly_vehicle_projects']) for r in util)
assert (nb,nv) == (29,58)
write('equipment_utilization_shares.csv', [dict(utilization_band=r['utilization_band'], battery_projects=r['battery_projects'], battery_pct=round(int(r['battery_projects'])/nb*100, 2), vehicle_projects=r['environmentally_friendly_vehicle_projects'], vehicle_pct=round(int(r['environmentally_friendly_vehicle_projects'])/nv*100, 2)) for r in util])

iea = []
for r in read('iea_consistency_inputs.csv'):
    d, s, h = map(float, (r['battery_demand_gwh'], r['japanese_supplier_share_pct'], r['share_rounding_half_width_pp']))
    iea.append(dict(market=r['market'], implied_gwh=round(d*s/100,6), lower_gwh=round(d*(s-h)/100,6), upper_gwh=round(d*(s+h)/100,6)))
write('iea_consistency_check.csv', iea)
by_market = {r['market']: r for r in iea}
assert by_market['us']['lower_gwh'] > by_market['global']['upper_gwh']

ownership = {int(r['year']):r for r in read('meti_ownership_2022_series.csv')}
def get(year, key): return float(ownership[year][key])
orig = sum(get(2015,k) for k in ('panasonic_share_pct','aesc_share_pct','other_japanese_share_pct'))
current = get(2020,'panasonic_share_pct')+get(2020,'other_japanese_share_pct')
retained = current+get(2020,'aesc_share_pct')
decline = orig-current
reclassification = retained-current
aesc_loss = get(2015,'aesc_share_pct')-get(2020,'aesc_share_pct')
write('ownership_check.csv', [dict(metric='2015_japan_pct',value=round(orig,6)),dict(metric='2020_contemporary_pct',value=round(current,6)),dict(metric='2020_retaining_aesc_pct',value=round(retained,6)),dict(metric='reclassification_share_of_decline_pct',value=round(reclassification/decline*100,6)),dict(metric='aesc_loss_and_reclassification_share_of_decline_pct',value=round((aesc_loss+reclassification)/decline*100,6))])

production = []
for r in read('meti_global_production_2025_series.csv'):
    production.append(dict(year=r['year'], estimated_japanese_production_gwh=round(float(r['global_production_gwh'])*float(r['japan_share_pct'])/100, 4)))
write('meti_estimated_japanese_production.csv', production)

funding = read('selected_public_funding.csv')
funding_rows = []
for field in ('rising_expenditure_jpy_billion', 'applied_battery_rd_initial_budget_jpy_billion', 'cev_expenditure_jpy_billion'):
    observed = [float(r[field]) for r in funding if r[field] != '']
    funding_rows.append(dict(category=field, observed_years=len(observed), total_jpy_billion=round(sum(observed), 3)))
write('selected_funding_totals.csv', funding_rows)

budgets = sum(float(r['allocation_jpy_billion']) for r in read('battery_supply_chain_budgets.csv'))
assert math.isclose(budgets,1105.2)
write('battery_supply_chain_budget_total.csv', [dict(total_jpy_billion=round(budgets, 3))])
print(f'Panasonic 2021–2023: composition {comp:.2f} pp; within-market {within:.2f} pp; total {change:.2f} pp')
print(f'Within-market share of decline: {within/change:.1%}')
print(f'Battery projects below 10% utilization: {util[0]["battery_projects"]}/{nb}')
print(f'Battery supply-chain budget allocations: {budgets:.1f} billion yen')
print('IEA check: minimum implied US volume exceeds maximum global volume.')
