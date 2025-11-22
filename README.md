# Testing Behavior in Agent-Authored Pull Requests

**Author:** Hammad Ahmad  
**Dataset:** AIDev (932,791 agent-authored pull requests)

---

## 📁 Repository Structure

```
AIDev-Testing-Behavior-Analysis/
│
├── README.md                           (This file)
│
├── 📊 Visualizations/
│   ├── rq1_test_types_analysis.png
│   └── rq2_developer_intervention_analysis.png
│
├── 📓 Experiments/                     (Jupyter Notebooks - Development Phase)
│   ├── 01_EDA/
│   │   └── 01_EDA_Dataset_Exploration.ipynb
│   ├── 02_RQ1/
│   │   └── 02_RQ1_Testing_Contribution.ipynb
│   └── 03_RQ2/
│       └── 03_RQ2_Developer_Intervention.ipynb
│
├── 🔧 Final_Scripts/                  (Python Scripts - Production Phase)
│   ├── 01_EDA_Dataset_Exploration.py
│   ├── 02_RQ1_Testing_Contribution.py
│   └── 03_RQ2_Developer_Intervention.py
│
├── 📊 Data/                            (Output CSV Files)
│   ├── RQ1/
│   │   ├── rq1_test_contribution_by_agent.csv
│   │   ├── rq1_test_types_by_agent_detailed.csv
│   │   └── rq1_data_with_classifications.csv
│   └── RQ2/
│       ├── rq2_merge_rates_analysis.csv
│       ├── rq2_merge_rates_detailed.csv
│       └── rq2_data_with_merge_status.csv
│
├── 📄 Report/
│   └── Testing_Behavior_Analysis_Report.pdf
│
└── 📋 Requirements.txt
```

---

## 🚀 How to Use

### Requirements
```bash
pip install -r Requirements.txt
```

### Run Analysis

**Option 1: Run Production Scripts (Clean, Optimized)**
```bash
cd Final_Scripts/

python 01_EDA_Dataset_Exploration.py
python 02_RQ1_Testing_Contribution.py
python 03_RQ2_Developer_Intervention.py
```

**Option 2: Explore Jupyter Notebooks (Development Process)**
```bash
cd Experiments/

jupyter notebook
```
- Open `01_EDA/01_EDA_Dataset_Exploration.ipynb`
- Open `02_RQ1/02_RQ1_Testing_Contribution.ipynb`
- Open `03_RQ2/03_RQ2_Developer_Intervention.ipynb`

---

## 📂 Folder Description

| Folder | Purpose | Files |
|--------|---------|-------|
| **Experiments/** | Development & testing phase (Jupyter notebooks show exploration and refinement) | 3 notebooks |
| **Final_Scripts/** | Production-ready code (clean, optimized Python scripts) | 3 scripts |
| **Visualizations/** | High-resolution figures for both RQ1 and RQ2 | 2 PNG files |
| **Data/RQ1/** | Output data from RQ1 analysis | 3 CSV files |
| **Data/RQ2/** | Output data from RQ2 analysis | 3 CSV files |
| **Report/** | Comprehensive analysis report with findings and implications | 1 PDF file |

---

## 📊 Output Files Generated

**When you run the scripts:**
- Visualizations (PNG) are saved in root directory
- CSV data files are saved to `Data/RQ1/` and `Data/RQ2/`
- Console output shows all statistics and findings

**See detailed findings in:** `Report/Testing_Behavior_Analysis_Report.pdf`

---

## ✅ Checklist

- [ ] Install requirements: `pip install -r Requirements.txt`
- [ ] Run Final_Scripts to generate analysis
- [ ] Check Data/ folder for CSV outputs
- [ ] View Visualizations/ for PNG figures
- [ ] Read Report/ for complete findings and analysis
- [ ] (Optional) Explore Experiments/ to see development process

---

**Status:** ✓ Complete and Ready