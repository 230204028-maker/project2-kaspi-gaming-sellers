"""Reproduce the SYNTHETIC matched-order scenarios for the Kaspi.kz student case.
All item prices, margins, destinations and orders are simulated. Published Kaspi tariffs
are applied later in analysis.ipynb. No order-level Kaspi records are used.
"""
import numpy as np
import pandas as pd
from pathlib import Path

SEED=4232026
rng=np.random.default_rng(SEED)
N=3600
out=Path(__file__).resolve().parent
category_spec = {
    'Gaming mouse': (0.22, (2100,17500), (0.09,0.40), (0.70,0.85)),
    'Mechanical keyboard': (0.21, (6500,53000), (0.65,2.15), (0.70,0.83)),
    'Gaming headset': (0.16, (4300,62000), (0.25,1.55), (0.70,0.84)),
    'Mouse pad': (0.13, (1200,11500), (0.16,0.85), (0.68,0.83)),
    'Gaming monitor': (0.16, (43000,195000), (3.50,10.5), (0.75,0.89)),
    'Graphics card': (0.12, (67000,390000), (0.80,2.90), (0.79,0.90)),
}
names=list(category_spec)
probs=np.array([category_spec[k][0] for k in names]); probs=probs/probs.sum()
product=rng.choice(names,size=N,p=probs)
weights=[]; prices=[]; cogs=[]
for cat in product:
    _, (low,high), (wlow,whigh), (clow,chigh)=category_spec[cat]
    # lognormal-style prices and realistic monotonic weight variability
    p=round(np.exp(rng.uniform(np.log(low),np.log(high)))/100)*100
    w=np.round(rng.uniform(wlow,whigh),2)
    prices.append(int(p)); weights.append(float(w)); cogs.append(round(rng.uniform(clow,chigh),4))
base=pd.DataFrame({'scenario_id':[f'SC{i:05d}' for i in range(1,N+1)],
 'seller_id':rng.choice([f'SELLER_{i:03d}' for i in range(1,81)],size=N),
 'product_category':product,'sale_price_kzt':prices,'shipping_weight_kg':weights,
 'assumed_cogs_share':cogs,'delivery_route':rng.choice(['city','national','express'],size=N,p=[.51,.34,.15]),
 'origin_city':rng.choice(['Almaty','Astana','Shymkent','Karaganda'],size=N,p=[.52,.24,.15,.09])})
destination=[]
for row in base.itertuples():
    if row.delivery_route in ('city','express'): dest=row.origin_city
    else:
        arr=[x for x in ['Almaty','Astana','Shymkent','Karaganda','Aktobe','Pavlodar'] if x!=row.origin_city]
        dest=rng.choice(arr)
    destination.append(dest)
base['destination_city']=destination
# Every year observes the SAME hypothetical product-price-weight-route scenario.
# The historical comparison is counterfactual, not a panel of real observed sellers.
mo=rng.integers(2,7,size=N)
day=np.array([rng.integers(3,29) if m==2 else rng.integers(1,29) for m in mo])
rows=[]
for year in (2025,2026):
    copy=base.copy()
    copy['period']=year
    copy['order_date']=[f'{year}-{m:02d}-{d:02d}' for m,d in zip(mo,day)]
    rows.append(copy)
raw=pd.concat(rows,ignore_index=True)
raw=raw[['scenario_id','period','order_date','seller_id','product_category','sale_price_kzt',
         'shipping_weight_kg','delivery_route','origin_city','destination_city','assumed_cogs_share']]
# Intentional, documented raw-data issues. Apply to paired scenario IDs to maintain comparability.
scenario_list=np.arange(N)
missing_price=rng.choice(scenario_list,size=16,replace=False)
for idx in missing_price:
    raw.loc[raw['scenario_id']==base.iloc[idx]['scenario_id'],'sale_price_kzt']=np.nan
weight_missing=rng.choice(np.setdiff1d(scenario_list,missing_price),size=35,replace=False)
for idx in weight_missing:
    raw.loc[raw['scenario_id']==base.iloc[idx]['scenario_id'],'shipping_weight_kg']=np.nan
weight_negative=rng.choice(np.setdiff1d(scenario_list,np.union1d(missing_price,weight_missing)),size=24,replace=False)
for idx in weight_negative:
    raw.loc[raw['scenario_id']==base.iloc[idx]['scenario_id'],'shipping_weight_kg']=-2.0
# Some numerics are delivered as strings, mixed dates/labels.
raw['sale_price_kzt']=raw['sale_price_kzt'].astype(object)
string_idx=rng.choice(raw.index,size=115,replace=False)
for idx in string_idx:
    if pd.notna(raw.at[idx,'sale_price_kzt']):
        raw.at[idx,'sale_price_kzt']=f"{int(float(raw.at[idx,'sale_price_kzt'])):,} KZT"
raw['shipping_weight_kg']=raw['shipping_weight_kg'].astype(object)
w_idx=rng.choice(raw.index,size=90,replace=False)
for idx in w_idx:
    if pd.notna(raw.at[idx,'shipping_weight_kg']) and float(raw.at[idx,'shipping_weight_kg'])>0:
        raw.at[idx,'shipping_weight_kg']=f"{float(raw.at[idx,'shipping_weight_kg']):.2f}".replace('.',',')+' kg'
cat_idx=rng.choice(raw.index,size=130,replace=False)
for idx in cat_idx: raw.at[idx,'product_category']=raw.at[idx,'product_category'].swapcase()
date_idx=rng.choice(raw.index,size=120,replace=False)
for idx in date_idx:
    raw.at[idx,'order_date']=pd.to_datetime(raw.at[idx,'order_date']).strftime('%d.%m.%Y')
missing_dest=rng.choice(raw.index,size=45,replace=False)
raw.loc[missing_dest,'destination_city']=np.nan
raw=pd.concat([raw,raw.sample(n=40,random_state=SEED)],ignore_index=True)
raw=raw.sample(frac=1,random_state=SEED).reset_index(drop=True)
raw.to_csv(out/'data_raw.csv',index=False)
print(f'Created {len(raw):,} synthetic raw records, {N} matched scenarios x 2 years + 40 duplicates. Seed={SEED}.')
