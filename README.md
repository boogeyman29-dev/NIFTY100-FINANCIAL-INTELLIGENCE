# NIFTY100 Financial Intelligence Dashboard

## Bluestock Fintech Data Analyst Internship Project

## Project Overview

NIFTY100 Financial Intelligence is a financial analytics project developed to analyze the performance of NIFTY100 listed companies.

The project uses data engineering, SQL analytics, Python, and Power BI to transform raw financial data into meaningful business insights.

---

# Objectives

* Build a financial data warehouse
* Clean and transform financial datasets
* Analyze company financial performance
* Create financial KPIs and ratios
* Develop an interactive Power BI dashboard

---

# Technology Stack

## Data Analysis

* Python
* Pandas
* Jupyter Notebook

## Database

* PostgreSQL
* SQL
* SQLAlchemy

## Visualization

* Power BI Desktop

## Development

* VS Code

---

# Project Architecture

```
Raw Financial Data

        ↓

Python ETL Pipeline

        ↓

PostgreSQL Data Warehouse

        ↓

SQL Analysis

        ↓

Power BI Dashboard
```

---

# Database Design

## Dimension Tables

* dim_company
* dim_year

## Fact Tables

* fact_profit_loss
* fact_balance_sheet
* fact_cash_flow

---

# Dashboard Pages

## 1. Executive Summary

Provides overall financial performance overview.

Includes:

* Sales
* Net Profit
* Company metrics

## 2. Profitability Analysis

Analyzes:

* Revenue
* Net Profit
* EPS
* Operating Profit Margin

## 3. Balance Sheet Analysis

Analyzes:

* Assets
* Borrowings
* Debt-to-Equity

## 4. Cash Flow Analysis

Analyzes:

* Operating Cash Flow
* Investing Cash Flow
* Financing Cash Flow
* Free Cash Flow

## 5. Company Comparison

Allows comparison between companies based on financial performance.

---

# Project Structure

```
NIFTY100-FINANCIAL-INTELLIGENCE

├── data
├── etl
├── notebooks
├── powerbi
├── reports
├── sql
├── tests
├── README.md
└── requirements.txt
```

---

# Key Outcomes

* Created a structured financial analytics pipeline
* Developed an analytical data warehouse
* Built an interactive Power BI dashboard
* Generated financial insights from company data

---

# Author

Data Analyst Intern
Bluestock Fintech
