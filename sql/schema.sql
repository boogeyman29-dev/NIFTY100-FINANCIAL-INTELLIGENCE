-- ==========================================
-- DIMENSION TABLES
-- ==========================================

CREATE TABLE IF NOT EXISTS dim_sector (
    sector_id SERIAL PRIMARY KEY,
    sector_name VARCHAR(100) UNIQUE,
    sector_code VARCHAR(20),
    description TEXT
);

CREATE TABLE IF NOT EXISTS dim_company (
    symbol VARCHAR(20) PRIMARY KEY,
    company_name VARCHAR(255),
    sector VARCHAR(100),
    company_logo TEXT,
    website TEXT,
    nse_url TEXT,
    bse_url TEXT,
    face_value NUMERIC,
    book_value NUMERIC,
    about_company TEXT
);

CREATE TABLE IF NOT EXISTS dim_year (
    year_id SERIAL PRIMARY KEY,
    year_label VARCHAR(50),
    fiscal_year INT,
    quarter VARCHAR(10),
    is_ttm BOOLEAN DEFAULT FALSE,
    is_half_year BOOLEAN DEFAULT FALSE,
    sort_order INT
);

CREATE TABLE IF NOT EXISTS dim_health_label (
    label_id SERIAL PRIMARY KEY,
    label_name VARCHAR(50),
    min_score NUMERIC,
    max_score NUMERIC,
    color_hex VARCHAR(20)
);

-- ==========================================
-- FACT TABLES
-- ==========================================

CREATE TABLE IF NOT EXISTS fact_profit_loss (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20),
    year_id INT,
    sales NUMERIC,
    expenses NUMERIC,
    operating_profit NUMERIC,
    opm_pct NUMERIC,
    interest NUMERIC,
    depreciation NUMERIC,
    net_profit NUMERIC,
    eps NUMERIC,
    dividend_payout_pct NUMERIC,

    net_profit_margin_pct NUMERIC,
    expense_ratio_pct NUMERIC,
    interest_coverage NUMERIC,

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol),
    FOREIGN KEY(year_id) REFERENCES dim_year(year_id)
);

CREATE TABLE IF NOT EXISTS fact_balance_sheet (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20),
    year_id INT,

    equity_capital NUMERIC,
    reserves NUMERIC,
    borrowings NUMERIC,
    other_liabilities NUMERIC,
    total_liabilities NUMERIC,

    fixed_assets NUMERIC,
    investments NUMERIC,
    other_assets NUMERIC,
    total_assets NUMERIC,

    debt_to_equity NUMERIC,
    equity_ratio NUMERIC,

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol),
    FOREIGN KEY(year_id) REFERENCES dim_year(year_id)
);

CREATE TABLE IF NOT EXISTS fact_cash_flow (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20),
    year_id INT,

    operating_activity NUMERIC,
    investing_activity NUMERIC,
    financing_activity NUMERIC,
    net_cash_flow NUMERIC,

    free_cash_flow NUMERIC,

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol),
    FOREIGN KEY(year_id) REFERENCES dim_year(year_id)
);

CREATE TABLE IF NOT EXISTS fact_analysis (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20),

    period_label VARCHAR(20),

    compounded_sales_growth_pct NUMERIC,
    compounded_profit_growth_pct NUMERIC,
    stock_price_cagr_pct NUMERIC,
    roe_pct NUMERIC,

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol)
);

CREATE TABLE IF NOT EXISTS fact_ml_scores (
    id SERIAL PRIMARY KEY,

    symbol VARCHAR(20),

    computed_at TIMESTAMP,
    overall_score NUMERIC,

    profitability_score NUMERIC,
    growth_score NUMERIC,
    leverage_score NUMERIC,
    cashflow_score NUMERIC,
    dividend_score NUMERIC,
    trend_score NUMERIC,

    health_label VARCHAR(50),

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol)
);

CREATE TABLE IF NOT EXISTS fact_pros_cons (
    id SERIAL PRIMARY KEY,

    symbol VARCHAR(20),

    is_pro BOOLEAN,
    category VARCHAR(100),

    text TEXT,

    source VARCHAR(50),
    confidence NUMERIC,

    generated_at TIMESTAMP,

    FOREIGN KEY(symbol) REFERENCES dim_company(symbol)
);