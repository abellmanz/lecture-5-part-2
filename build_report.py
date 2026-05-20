"""Build output/report.md from retail_sales_500.csv."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "retail_sales_500.csv"
OUT = ROOT / "output"
FIG = OUT / "figures"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATA)
    df["date"] = pd.to_datetime(df["date"])
    df["sales_amount"] = pd.to_numeric(df["sales_amount"], errors="coerce")
    df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce")

    # --- Inspection (after derived columns so missing/dtypes align) ---
    n_rows = len(df)

    # --- Assumptions (for report) ---
    assumptions = [
        "**Revenue** is the sum of `sales_amount` across rows (each row = one sale line, per synthetic generator).",
        "**Time** uses the `date` column as calendar day; months are **calendar months** in the data’s year/month (no timezone).",
        "Rows with invalid `sales_amount` after coercion would be excluded; this dataset has none.",
    ]

    revenue_total = df["sales_amount"].sum()

    by_region = (
        df.groupby("region", as_index=False)["sales_amount"]
        .sum()
        .rename(columns={"sales_amount": "revenue"})
        .sort_values("revenue", ascending=False)
    )
    by_region["pct_of_total"] = (by_region["revenue"] / revenue_total * 100).round(2)
    by_region["rank"] = range(1, len(by_region) + 1)
    by_region = by_region[["rank", "region", "revenue", "pct_of_total"]]

    by_cat = (
        df.groupby("product_category", as_index=False)["sales_amount"]
        .sum()
        .rename(columns={"sales_amount": "revenue"})
        .sort_values("revenue", ascending=False)
    )
    top3 = by_cat.head(3).reset_index(drop=True)
    top3["rank"] = range(1, 4)

    df["year_month"] = df["date"].dt.to_period("M").astype(str)
    n_cols = df.shape[1]
    missing = df.isna().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    dtypes_md = "\n".join(f"| `{c}` | {df[c].dtype} |" for c in df.columns)

    monthly = (
        df.groupby("year_month", as_index=False)["sales_amount"]
        .sum()
        .rename(columns={"sales_amount": "revenue"})
        .sort_values("year_month")
    )

    by_segment = (
        df.groupby("customer_segment", as_index=False)["sales_amount"]
        .sum()
        .rename(columns={"sales_amount": "revenue"})
        .sort_values("revenue", ascending=False)
    )
    by_segment["pct_of_total"] = (by_segment["revenue"] / revenue_total * 100).round(2)

    # Chart: one business question
    chart_q = "How did total revenue move month over month in the last 12 months?"
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(monthly["year_month"], monthly["revenue"], color="#2c5282", edgecolor="none")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue ($)")
    ax.set_title(chart_q)
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    chart_path = FIG / "monthly_revenue_trend.png"
    fig.savefig(chart_path, dpi=150)
    plt.close(fig)

    # --- Markdown tables ---
    def md_table(frame: pd.DataFrame, float_cols=None) -> str:
        float_cols = float_cols or []
        lines = ["| " + " | ".join(frame.columns) + " |", "| " + " | ".join("---" for _ in frame.columns) + " |"]
        for _, row in frame.iterrows():
            cells = []
            for c in frame.columns:
                v = row[c]
                if c in float_cols and pd.notna(v):
                    cells.append(f"{float(v):,.2f}")
                elif isinstance(v, float) and pd.notna(v):
                    cells.append(f"{v:,.2f}")
                else:
                    cells.append(str(v))
            lines.append("| " + " | ".join(cells) + " |")
        return "\n".join(lines)

    miss_rows = [f"| `{i}` | {int(missing[i])} | {missing_pct[i]} |" for i in df.columns]

    r1, r2 = by_region.iloc[0]["region"], by_region.iloc[1]["region"]
    c1, c2, c3 = top3.iloc[0]["product_category"], top3.iloc[1]["product_category"], top3.iloc[2]["product_category"]
    best_month = monthly.loc[monthly["revenue"].idxmax(), "year_month"]
    headline = (
        f"**{r1} and {r2} lead regional revenue** (${by_region.iloc[0]['revenue']:,.0f} and "
        f"${by_region.iloc[1]['revenue']:,.0f}), while **{c1}, {c2}, and {c3}** are the top three categories; "
        f"monthly revenue is uneven with the **strongest month {best_month} at ${monthly['revenue'].max():,.0f}**."
    )

    report = f"""# Retail sales analysis

## Data inspection

- **Shape:** {n_rows:,} rows × {n_cols} columns
- **dtypes:**

| column | dtype |
| --- | --- |
{dtypes_md}

- **Missing values:**

| column | missing_n | missing_% |
| --- | --- | --- |
{chr(10).join(miss_rows)}

## Assumptions

{chr(10).join("- " + a for a in assumptions)}

## Headline insight

{headline}

- **Total revenue (all rows):** ${revenue_total:,.2f}
- **Regions in file:** {df['region'].nunique()} · **Categories:** {df['product_category'].nunique()} · **Date span:** {df['date'].min().date()} → {df['date'].max().date()}

---

## Revenue by region (ranked)

**Question:** Which regions drive the most revenue?

{md_table(by_region, float_cols=["revenue", "pct_of_total"])}

---

## Top 3 product categories (by revenue)

**Question:** Which three categories contribute the most revenue?

| rank | product_category | revenue |
| --- | --- | --- |
"""
    for _, r in top3.iterrows():
        report += f"| {int(r['rank'])} | {r['product_category']} | {r['revenue']:,.2f} |\n"

    report += f"""
---

## Monthly revenue trend

**Question:** {chart_q}

![Monthly revenue](figures/monthly_revenue_trend.png)

| year_month | revenue |
| --- | --- |
"""
    for _, r in monthly.iterrows():
        report += f"| {r['year_month']} | {r['revenue']:,.2f} |\n"

    report += f"""
---

## Customer segment breakdown

**Question:** How is revenue distributed across customer segments?

{md_table(by_segment, float_cols=["revenue", "pct_of_total"])}

---

*Generated from `{DATA.name}`; chart saved to `{chart_path.relative_to(ROOT)}`.*
"""

    out_md = OUT / "report.md"
    out_md.write_text(report, encoding="utf-8")
    print(f"Wrote {out_md}")


if __name__ == "__main__":
    main()
