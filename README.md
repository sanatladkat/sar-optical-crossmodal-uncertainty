# 🛰️ Uncertainty-Aware Multi-Modal Agricultural Monitoring for Monsoon-Driven Landscapes

![Hero Map](outputs/maps/hero_uncertainty_map.png)
*Left: Raw Sentinel-2 Optical Composite (Heavily Occluded). Middle: SAR-Derived Crop Probability. Right: Cross-Modal Uncertainty Heatmap isolating sensor failure zones.*

### 🌍 The Impact
**Enabling reliable agricultural monitoring in cloud-heavy monsoon regions by quantifying multi-modal satellite data uncertainty.**

Standard Earth Observation (EO) pipelines fail silently during the monsoon season. Optical sensors (Sentinel-2) are blocked by persistent cloud cover, and legacy ground-truth labels (ESA WorldCover) systematically misclassify fragmented smallholder farms. 

This project shifts EO monitoring from a binary classification task to a probabilistic uncertainty problem. Instead of forcing a prediction through clouds, this pipeline outputs an **Uncertainty Heatmap**, allowing stakeholders (agritech, parametric insurance, government) to know exactly where satellite predictions can be trusted, and where field teams must be deployed.

---

## 🔍 The Phenomenon: The Monsoon Illusion

Most remote sensing models treat the Indian monsoon as a "missing data" problem. But optical occlusion doesn't just result in blank pixels—it results in confident, incorrect guesses. 

By separating the structural truth (Sentinel-1 SAR) from the spectral illusion (Sentinel-2 Optical), we can visualize the exact moment the optical sensor fails:

![Clear vs Occluded Skies](outputs/figures/two_panel_disagreement.png)
*Statistical validation demonstrates a 119% spike in cross-modal disagreement when cloud occlusion crosses the 80% threshold. The optical model collapses into the 0.4–0.6 "guessing" zone, while the SAR model maintains high structural confidence.*

---

## 🧪 The Engine: Quantifying Disagreement

> **Core Scientific Claim:** Optical–SAR predictive disagreement, quantified via probability divergence and entropy difference, is a stable and spatially coherent proxy for agricultural monitoring uncertainty.

To make this visual phenomenon actionable, the pipeline calculates a continuous cross-modal disagreement metric ($U_{disagreement}$) at the pixel level:

`U_disagreement = |P_SAR(crop) - P_OPTICAL(crop)| + λ * |H_SAR - H_OPTICAL|`
*(Where P = class probability, H = Shannon entropy, and λ = weighting factor)*

![Uncertainty Metric Heatmap](outputs/figures/binned_u_disagreement_heatmap.png)
*Visual proof of the metric's stability: Uncertainty remains near zero (dark purple) when sensors agree, scaling smoothly to maximum dissonance (bright yellow) when optical and SAR models completely contradict each other.*

---

## 🚀 Key Discoveries & Results

1. **Quantified Sensor Failure:** As shown above, optical-SAR divergence is not random noise; it is a highly sensitive, extractable proxy for spatial uncertainty under heavy cloud cover.
2. **Weak-Label Noise Detection:** Using Confident Learning (`cleanlab`), the SAR structural baseline evaluated 10,000 weak labels from ESA WorldCover 10m. The model successfully flagged **~25% (2,518 pixels) as structurally impossible**, identifying 1,830 "Missed Crops" where the global dataset failed to detect fragmented Indian agriculture.
3. **Spatial Coherence:** The resulting uncertainty heatmaps successfully isolate highly fragmented farm boundaries and flooded transition zones, providing actionable risk maps for down-stream decision making.

---

## ⚙️ System Architecture & Tech Stack

To ensure reproducibility and bypass local hardware constraints, heavy spatial processing is delegated to Google's servers, while probabilistic ML and dataset criticism run locally.

* **Cloud Processing:** Google Earth Engine (Python API)
* **Satellites:** Sentinel-1 (GRD, VV/VH) & Sentinel-2 (L2A, Cloud Probability)
* **Machine Learning:** Scikit-Learn (Random Forests), Cleanlab (Confident Learning)
* **Geospatial Stack:** GDAL, Rasterio, Pandas, NumPy, GeoPandas

## 📂 Repository Structure

```text
uncertainty-agri-monitor/
├── data/
│   ├── 01_raw/                 # GEE extracted multi-modal stack
│   ├── 02_processed/           # Cleanlab-verified ground truth
├── notebooks/
│   ├── 01_gee_stratified_sampling.ipynb  # Cloud extraction & temporal compositing
│   ├── 02_baseline_models.ipynb          # S1 vs S2 model training
│   ├── 03_crossmodal_metric.ipynb        # Statistical validation of U_disagreement
│   ├── 04_proofs_and_viz.ipynb           # Divergence scatter plots
│   ├── 05_weak_label_noise.ipynb         # Cleanlab dataset criticism
│   └── 06_spatial_mapping.ipynb          # Local patch inference & map generation
├── src/
│   └── metrics.py              # Mathematical definition of U_disagreement
├── outputs/
│   ├── maps/                   # Final 3-panel hero map
│   └── figures/                # Scatter plots and metric heatmaps
└── environment.yml             # Optimized low-RAM Conda environment
```

## 🛠️ How to Run

1. Clone the repository and install the environment:
   ```bash
   conda env create -f environment.yml
   conda activate geo-uncertainty
   ```
2. Authenticate Google Earth Engine:
   ```bash
   earthengine authenticate
   ```
3. Run the notebooks in sequential order starting from `01_gee_stratified_sampling.ipynb`.
