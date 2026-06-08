# 🛒 Store Sales Forecasting Pipeline - Lab 3

This repository contains the complete data engineering pipeline built to ingest, clean, structure, and visualize sales data from the Corporación Favorita (Ecuador) supermarket chain. The system is engineered using a robust **Local Data Pipeline Architecture**, directly connecting a **Microsoft SQL Server** relational database management system with **Python** for advanced analytical operations.

## 📌 Architectural Overview
Unlike standard cloud-based notebook solutions, this project adopts a production-oriented local development approach to handle large-scale datasets efficiently:
1. **Storage & Normalization:** Raw data sheets are structured into relational schemas and managed locally within **Microsoft SQL Server** to ensure data integrity.
2. **Data Extraction Pipeline:** Python leverages the `pyodbc` driver to establish an authenticated connection to the local database instance, pulling integrated data via optimized multi-table `JOIN` queries.
3. **Analytics & Visualization:** Utilizing `pandas`, `matplotlib`, and `seaborn`, the pipeline processes historical sales records and automatically exports publication-ready analytical charts.

---

## 📂 Project Directory Structure
```text
LAB3 DATASETS STORE SALE/
├── .gitignore              # Excludes environment folders and heavy raw Kaggle CSV datasets (>100MB)
├── README.md               # System documentation and setup guide
├── check_csv.py            # Diagnostic script validating primary keys and data constraints
├── master_clean_data.csv   # Consolidated master dataset post-ETL processing
├── charts/                 # Automated output directory for analytical visualizations
│   ├── top_5_mat_hang.png  # Product family distribution plot
│   └── xu_huong_doanh_so.png # Chronological sales trend plot
├── SQL Sever Design & Manipulation/   # Relational database layer
│   ├── Schema.sql          # Data Definition Language (DDL) scripts establishing PK/FK constraints
│   └── FilteringData.sql   # Data Manipulation Language (DML) queries for analytical extraction
├── Task_03_Extraction/
│   └── extract_data.py     # Python script executing automated DB connection and raw dataframe loading
├── Task_04_Analysis/
│   └── query_analysis.py   # Analytical layer computing KPI metrics (monthly run-rates, product mix)
└── Task_05_Visualization/
    └── visualization.py    # Seaborn execution script rendering statistical plots to /charts
