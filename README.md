# megabus Meta Ads Research Dataset

A structured research project for collecting and analysing publicly visible megabus advertisements in the Meta Ad Library.

## Scope
- Advertiser keyword: **megabus**
- Research market: **United Kingdom (GB)**
- Source: [Meta Ad Library search](https://www.facebook.com/ads/library/?active_status=all&ad_type=ALL&country=GB&q=megabus&search_type=keyword)
- Dataset files: CSV and JSON
- Analysis: Python validation and summary notebook

## Current dataset status
The repository starts with an **empty dataset template**. No advertisement records have been added yet. Only enter details that can be read from the Meta Ad Library or supporting screenshots. Do not guess Ad IDs, Page IDs, dates, copy, platforms, or snapshot links.

## Dataset fields
| Field | Description |
|---|---|
| ad_id | Meta Ad Library Ad ID |
| page_name | Advertiser/Page name shown by Meta |
| page_id | Page ID, only when independently visible/verified |
| ad_text | Main ad copy |
| headline | Ad headline, if shown |
| description | Link description, if shown |
| start_date | First shown / start date (YYYY-MM-DD) |
| end_date | End date, if shown; otherwise blank |
| platforms | Platforms displayed by Meta |
| media_type | Image, video, carousel, or other visible format |
| image_path | Optional locally stored reference filename |
| ad_snapshot_url | Ad Library snapshot URL copied from the source |
| country | Country filter used (GB) |
| collection_date | Date the record was collected (YYYY-MM-DD) |
| notes | Uncertainty, missing fields, and verification notes |

## Getting started
1. Open the Meta Ad Library search link above and confirm the country filter is United Kingdom.
2. Open an ad and transcribe only information visible in the listing/details.
3. Keep unknown values blank. In particular, **do not use an Ad ID as a Page ID**.
4. Add records to `data/megabus_ads.csv` using the exact header.
5. Run the validator:

```bash
pip install -r requirements.txt
python src/validate_ads.py
```

6. Open `notebooks/Megabus_Meta_Ads.ipynb` in Google Colab or Jupyter to validate, summarise, and export the dataset.

## Notes
- This project does not use an authenticated Meta API token. API access is not assumed.
- Collection should follow Meta Ad Library access rules. Do not bypass login prompts, CAPTCHAs, rate limits, or other access controls.
- Public visibility does not automatically grant permission to reuse ad creative. Respect applicable copyright and platform terms.
- Blank fields mean the information has not been verified; they are not invitations to infer values.

## Repository structure
```
data/
  megabus_ads.csv
  megabus_ads.json
notebooks/
  Megabus_Meta_Ads.ipynb
src/
  validate_ads.py
requirements.txt
```
