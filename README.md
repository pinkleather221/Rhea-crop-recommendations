
# Rhea Data Science Internship Assessment

**Author:** Nelly Mogere  
**Dataset:** Crop Yield Dataset (Kaggle, 1M records)  
**Date:** June 2025
**Dashboard** https://rhea-crop-recommendations-tzn9ps8dvzseokvupsefby.streamlit.app/

## Project Overview

This submission covers all five tasks in the Rhea Data Science Assessment plus the bonus LLM task. The dataset was sourced from Kaggle and contains 1,000,000 records across 6 crops, 4 regions, 6 soil types, and various climate variables.

## Files Included

| File | Description |
|------|-------------|
| `Rhea_Crop_Yield_Assessment.ipynb` | Main Jupyter Notebook with all tasks |
| `crop_yield_cleaned.csv` | Cleaned dataset (999,769 rows) |
| `README.md` | This file |
| `app.py` | Streamlit dashboard (bonus) |
| `requirements.txt` | Python dependencies |
| `viz1_yield_by_crop.png` | Yield distribution by crop |
| `viz2_correlation_heatmap.png` | Feature correlation heatmap |
| `viz3_crop_freq_region_yield.png` | Crop frequency and regional yield |
| `viz4_rainfall_temp_vs_yield.png` | Climate vs yield scatter plots |
| `viz5_fertilizer_irrigation_yield.png` | Input impact on yield |
| `viz6_soil_crop_heatmap.png` | Soil type x crop yield heatmap |

## Tasks Summary

- **Task 1 — Data Sourcing (20 marks):** Kaggle crop yield dataset with 1M rows, 10 columns covering soil, climate, crop, and yield variables.
- **Task 2 — Data Cleaning (25 marks):** Removed 231 negative yield rows, standardised string casing, verified dtypes, rounded floats. Final shape: 999,769 rows.
- **Task 3 — EDA (25 marks):** 6 visualisations and 6 insights covering yield distributions, correlations, climate effects, soil impact, and input (fertilizer/irrigation) analysis.
- **Task 4 — Feature Engineering (20 marks):** 4 new features: Growing Condition Index, Input Intensity Score, Soil Suitability Category, Harvest Efficiency Ratio.
- **Task 5 — Recommendation Logic (10 marks):** Rule-based filtering combined with nearest-neighbour similarity matching. No ML model required.
- **Bonus — LLM Insights (10 marks):** Gemini API used to surface cross-variable patterns from dataset statistics.

## Running the Notebook

```bash
pip install -r requirements.txt
jupyter notebook Rhea_Crop_Yield_Assessment.ipynb
```

Place `crop_yield.csv` (original) in the same directory before running from scratch, or use `crop_yield_cleaned.csv` directly for Tasks 3 onwards.

## Running the Streamlit Dashboard

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app reads `crop_yield_cleaned.csv` from the same folder. If the file is not found it falls back to `crop_yield.csv`, and if neither exists it generates synthetic demo data so the UI can be explored immediately.

## Dataset Source

Kaggle — Crop Yield Dataset  
Format: CSV | Rows: 1,000,000 | Columns: 10
