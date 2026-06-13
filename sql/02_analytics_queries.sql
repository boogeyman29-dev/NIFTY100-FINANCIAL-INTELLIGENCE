SELECT
    c.company_name,
    y.year,
    p.net_profit
FROM fact_profit_loss p
JOIN dim_company c
    ON p.symbol = c.symbol
JOIN dim_year y
    ON p.year_id = y.year_id
ORDER BY p.net_profit DESC
LIMIT 10;