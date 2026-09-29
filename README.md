# 🛒 Favorita Sales SQL Pipeline

A local data engineering and analytics pipeline for sales data from **Corporación Favorita**, an Ecuadorian supermarket chain. It stores the data in **Microsoft SQL Server**, extracts it into **Python** with `pyodbc`, computes sales metrics with `pandas`, and exports charts with `matplotlib` and `seaborn`.

> Originally developed as **Lab 3** of a university data course.

## Table of Contents

- [Overview](#overview)
- [Pipeline Architecture](#pipeline-architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Running the Pipeline](#running-the-pipeline)
- [Outputs](#outputs)
- [Tech Stack](#tech-stack)
- [Notes](#notes)

## Overview

Instead of working in a cloud notebook, this project uses a local, production-style setup to handle a large dataset:

1. **Storage and normalization.** Raw data is organized into a relational schema with primary and foreign key constraints in Microsoft SQL Server.
2. **Extraction.** Python connects to the local SQL Server instance through `pyodbc` and pulls integrated data using multi-table `JOIN` queries.
3. **Analysis and visualization.** `pandas` computes KPIs such as monthly sales trends and product mix, and `matplotlib` and `seaborn` render the charts.

## Pipeline Architecture

```
 Raw CSV data      SQL Server         Python extraction       Analysis           Charts
 (Kaggle)    ───▶  Schema.sql   ───▶  extract_data.py  ───▶  query_analysis.py ─▶ visualization.py
                   FilteringData.sql  (pyodbc + JOINs)       (pandas KPIs)       (charts/)
```

## Project Structure

```
Lab3_Store_Sales/
├── .gitignore                          # Excludes environments and large raw CSV files (>100 MB)
├── README.md                           # Project documentation
├── check_csv.py                        # Validates primary keys and data constraints
├── master_clean_data.csv               # Consolidated dataset after ETL (if present locally)
├── charts/                             # Generated charts
│   ├── top_5_mat_hang.png              # Top product families
│   └── xu_huong_doanh_so.png           # Sales trend over time
├── SQL Sever Design & Manipulation/    # Database layer
│   ├── Schema.sql                      # DDL: tables and PK/FK constraints
│   └── FilteringData.sql               # DML: queries for analytical extraction
├── Task_03_Extraction/
│   └── extract_data.py                 # Connects to SQL Server and loads data into DataFrames
├── Task_04_Analysis/
│   └── query_analysis.py               # Computes KPIs (monthly run-rates, product mix)
└── Task_05_Visualization/
    └── visualization.py                # Renders plots into charts/
```

## Getting Started

### Prerequisites

- Python 3.8 or newer
- Microsoft SQL Server (Express edition is enough) and a client such as SQL Server Management Studio
- [Microsoft ODBC Driver for SQL Server](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server)
- The raw dataset from Kaggle, the **Store Sales - Time Series Forecasting** competition, which is based on Favorita data

### Installation

```bash
git clone https://github.com/NguyenBaTam-tristan/Lab3_Store_Sales.git
cd Lab3_Store_Sales
pip install pandas pyodbc matplotlib seaborn
```

### Database setup

1. Create a new database in SQL Server.
2. Run `SQL Sever Design & Manipulation/Schema.sql` to create the tables and constraints.
3. Import the raw Kaggle CSV files into the tables. They are not stored in this repo because of their size.
4. Open `Task_03_Extraction/extract_data.py` and update the connection settings (server name, database name, driver) to match your machine.

## Running the Pipeline

Run each stage from the project root:

```bash
# Optional: validate keys and constraints in the CSV data
python check_csv.py

# 1. Extract data from SQL Server
python Task_03_Extraction/extract_data.py

# 2. Compute KPIs and metrics
python Task_04_Analysis/query_analysis.py

# 3. Generate charts into charts/
python Task_05_Visualization/visualization.py
```

## Outputs

| Chart | Description |
|-------|-------------|
| `charts/top_5_mat_hang.png` | The top 5 product families by sales |
| `charts/xu_huong_doanh_so.png` | Sales trend over time |

## Tech Stack

| Purpose | Tool |
|---------|------|
| Database | Microsoft SQL Server (T-SQL) |
| Database connection | pyodbc |
| Data processing | pandas |
| Visualization | matplotlib, seaborn |
| Language | Python |

## Notes

- The raw Kaggle CSV files are excluded from the repo (`.gitignore`) because they exceed GitHub's file size limits.
- The folder name `SQL Sever Design & Manipulation` contains a typo ("Sever"). Rename it to `SQL Server Design & Manipulation` if you prefer, and update any paths that refer to it.
- Chart file names are in Vietnamese: `top_5_mat_hang` means "top 5 product categories" and `xu_huong_doanh_so` means "sales trend".
