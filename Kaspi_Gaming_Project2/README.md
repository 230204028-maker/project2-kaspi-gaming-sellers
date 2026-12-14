# Kaspi.kz Gaming Sellers — Data Analytics Project 2

**Research:** Delivery-fee bottleneck for Kazakhstan gaming peripheral and PC-component marketplace sellers.  
**Status:** Completed, reproducible **synthetic scenario** study, anchored to *real* Kaspi seller tariff documents for 2025 and 2026.  
**Research and source-access date:** 2026-12-15.  
**Important:** This project is not affiliated with Kaspi.kz. No actual merchant transactions or margins are used.

## Manager answer first

Published seller shipping tariffs changed between 2025 and 2026. Comparing the same hypothetical gaming order under each year's real published tariff rules, the KZT 10,000–14,999 bracket had a mean VAT-inclusive fee rise of **KZT 620**, against **KZT 268** for orders above KZT 15,000; the modelled difference is about **KZT 352** (Welch test p<0.001). For the same 2026 modelled order worth at least KZT 10,000, delivery across Kazakhstan cost **KZT 267 more on average** than city delivery (paired test p<0.001). These tests quantify **hypothetical baskets under official tariff rules**, *not observed real merchant losses*.

## Question → bottleneck → H1 → H0 → data → tests → action

- **Problem:** Tariff changes make gaming merchants' per-order shipping costs harder to predict.
- **Bottleneck:** Seller-side shipping charge deducted after fulfilment.
- **Process:** List SKU → purchase → fulfil → Kaspi seller shipping charge → contribution available for merchant.
- **Four possible causes:** (i) order-value threshold, (ii) delivery zone, (iii) weight bracket, (iv) low starting merchandise contribution. Focus on (i) and (ii).
- **H0_1:** 2025–2026 modelled fee increases for 10–15k and >15k baskets are equal or reversed. **H1_1:** higher for 10–15k. Welch t-test, one-sided, alpha 0.05.
- **H0_2:** matched 2026 national route charge is not higher than same basket delivered locally. **H1_2:** national is higher. Paired t-test, one-sided, alpha 0.05.
- **Advice:** Audit real invoiced orders around the 10k price threshold; compare fulfilment routes and work with seller-level costs and credits before implementing price changes.

## Reproduce from scratch

1. Python 3.10+ (libraries: `numpy`, `pandas`, `scipy`, `matplotlib`, `nbformat`, `jupyter` / Google Colab).
2. Optionally run `python generate_raw.py` to rebuild synthetic raw data with fixed seed **4232026**; `data_raw.csv` is already included.
3. Open `analysis.ipynb` in Jupyter **from this folder** and `Run All`. It reads `data_raw.csv`, cleans it, applies official rate tables, runs two tests and saves `data_clean.csv` plus `charts/project_dashboard.png`.
4. Open `memo.pdf` for the management decision and `data_note.pdf` for provenance and bias. Check `data_dictionary.csv` for every field's type, units, allowed range and missing code.
5. For public GitHub submission: upload the **contents of this folder** to a public repository. Send the professor only the repository link with the required email subject.

## Files

| Name | Purpose |
|---|---|
| `data_raw.csv` | 7,240 **simulated** dirty rows incl. 40 duplicate rows |
| `data_clean.csv` | 7,168 cleaned, auditable model rows / 19 columns |
| `analysis.ipynb` | Executed notebook containing all cleaning, tariff lookups, tests, plots and interpretation |
| `generate_raw.py` | Recreates raw file (seed 4232026) |
| `data_dictionary.csv` | Column meaning, type, unit, allowed range, missing handling |
| `data_note.pdf` | One-page provenance / bias note |
| `memo.pdf` | One-page manager memo: issue → test → advice |
| `sources.md` | Primary source URLs and access dates |
| `charts/project_dashboard.png` | 4-panel results summary |

## Careful interpretation

The price brackets and fees come from **Kaspi's official 2025 and 2026 documents**. Synthetic baskets are *not* a representative sample of Kaspi merchants. Price bands, destinations and cost ratios were simulated; actual prices, net shipping charges, retailer VAT treatment, merchant discounts and margin impacts are unknown. `p < .05` means the test found a difference in **the chosen synthetic scenarios**, not that the observed business effect has been measured or causally proven. The illustrative `contribution_after_shipping` metric excludes marketplace commissions.

Three independent types of external evidence support the case: Kaspi's two dated tariff appendices, Kaspi's official explanation of changes, and public Kazakhstan VAT documentation. See [sources.md](sources.md).

## Public GitHub submission

- Repository title suggestion: `project2-kaspi-gaming-sellers`
- Visibility: **Public** (open the repository in a private browser window to verify access).
- File size: each file is well below the 100 MB GitHub limit.
- Email subject: `DA Project 2 Task 2 | <Group> | Kaspi.kz | <Surname Name>`
- Email body: **the public repository URL only**.

*For Task 1 of the course brief, a separate professor-provided `candidates_500_dirty.csv` is still needed. This Kaspi repository addresses Task 2 only.*
