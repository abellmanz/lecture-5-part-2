# Retail sales analysis

## Data inspection

- **Shape:** 500 rows × 7 columns
- **dtypes:**

| column | dtype |
| --- | --- |
| `date` | datetime64[ns] |
| `product_category` | object |
| `region` | object |
| `sales_amount` | float64 |
| `units_sold` | int64 |
| `customer_segment` | object |
| `year_month` | object |

- **Missing values:**

| column | missing_n | missing_% |
| --- | --- | --- |
| `date` | 0 | 0.0 |
| `product_category` | 0 | 0.0 |
| `region` | 0 | 0.0 |
| `sales_amount` | 0 | 0.0 |
| `units_sold` | 0 | 0.0 |
| `customer_segment` | 0 | 0.0 |
| `year_month` | 0 | 0.0 |

## Assumptions

- **Revenue** is the sum of `sales_amount` across rows (each row = one sale line, per synthetic generator).
- **Time** uses the `date` column as calendar day; months are **calendar months** in the data’s year/month (no timezone).
- Rows with invalid `sales_amount` after coercion would be excluded; this dataset has none.

## Headline insight

**Midwest and Southwest lead regional revenue** ($61,319 and $59,334), while **Electronics, Home, and Apparel** are the top three categories; monthly revenue is uneven with the **strongest month 2025-08 at $44,522**.

- **Total revenue (all rows):** $307,639.26
- **Regions in file:** 8 · **Categories:** 5 · **Date span:** 2025-05-20 → 2026-05-18

---

## Revenue by region (ranked)

**Question:** Which regions drive the most revenue?

| rank | region | revenue | pct_of_total |
| --- | --- | --- | --- |
| 1 | Midwest | 61,319.02 | 19.93 |
| 2 | Southwest | 59,333.99 | 19.29 |
| 3 | Southeast | 41,929.64 | 13.63 |
| 4 | South | 38,819.84 | 12.62 |
| 5 | Northeast | 34,378.36 | 11.17 |
| 6 | West | 30,608.14 | 9.95 |
| 7 | Pacific Northwest | 22,916.48 | 7.45 |
| 8 | Mountain | 18,333.79 | 5.96 |

---

## Top 3 product categories (by revenue)

**Question:** Which three categories contribute the most revenue?

| rank | product_category | revenue |
| --- | --- | --- |
| 1 | Electronics | 140,369.20 |
| 2 | Home | 64,456.14 |
| 3 | Apparel | 62,800.58 |

---

## Monthly revenue trend

**Question:** How did total revenue move month over month in the last 12 months?

![Monthly revenue](figures/monthly_revenue_trend.png)

| year_month | revenue |
| --- | --- |
| 2025-05 | 9,962.45 |
| 2025-06 | 25,988.66 |
| 2025-07 | 30,260.98 |
| 2025-08 | 44,521.74 |
| 2025-09 | 19,493.87 |
| 2025-10 | 8,638.56 |
| 2025-11 | 28,027.88 |
| 2025-12 | 19,440.95 |
| 2026-01 | 34,873.89 |
| 2026-02 | 14,421.64 |
| 2026-03 | 24,501.45 |
| 2026-04 | 16,836.02 |
| 2026-05 | 30,671.17 |

---

## Customer segment breakdown

**Question:** How is revenue distributed across customer segments?

| customer_segment | revenue | pct_of_total |
| --- | --- | --- |
| Subscription | 81,768.78 | 26.58 |
| Loyalty_Tier_Gold | 76,722.57 | 24.94 |
| Budget | 51,748.85 | 16.82 |
| Value | 38,997.45 | 12.68 |
| Affluent | 33,668.49 | 10.94 |
| Mainstream | 24,733.12 | 8.04 |

---

*Generated from `retail_sales_500.csv`; chart saved to `output\figures\monthly_revenue_trend.png`.*
