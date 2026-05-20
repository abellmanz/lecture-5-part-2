"""Generate a realistic 500-row retail sales CSV for the last 12 months."""

import csv
import random
from datetime import date, timedelta

random.seed(42)

PRODUCT_CATEGORIES = ["Electronics", "Apparel", "Home", "Food", "Beauty"]

REGIONS = [
    "Northeast",
    "Midwest",
    "South",
    "West",
    "Pacific Northwest",
    "Mountain",
    "Southeast",
    "Southwest",
]

# Typical B2C / retail segments
CUSTOMER_SEGMENTS = [
    "Budget",
    "Value",
    "Mainstream",
    "Affluent",
    "Loyalty_Tier_Gold",
    "Subscription",
]

# Rough base price per category (guides sales_amount vs units correlation)
CATEGORY_UNIT_PRICE = {
    "Electronics": (45, 380),
    "Apparel": (18, 120),
    "Home": (25, 200),
    "Food": (4, 45),
    "Beauty": (12, 85),
}


def random_date_in_last_12_months(today: date) -> date:
    start = today - timedelta(days=365)
    delta_days = (today - start).days
    return start + timedelta(days=random.randint(0, delta_days))


def main() -> None:
    today = date.today()
    out_path = "retail_sales_500.csv"
    rows = 500

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "date",
                "product_category",
                "region",
                "sales_amount",
                "units_sold",
                "customer_segment",
            ]
        )

        for _ in range(rows):
            cat = random.choice(PRODUCT_CATEGORIES)
            low, high = CATEGORY_UNIT_PRICE[cat]
            unit_price = round(random.uniform(low, high), 2)
            # Skew toward smaller baskets; occasional bulk
            units = max(1, int(random.lognormvariate(1.2, 0.65)))
            if random.random() < 0.08:
                units = random.randint(15, 80)

            base = round(unit_price * units, 2)
            # Promotions / returns / rounding noise (~ -5% to +3%)
            noise = random.uniform(0.95, 1.03)
            sales_amount = round(max(0.99, base * noise), 2)

            writer.writerow(
                [
                    random_date_in_last_12_months(today).isoformat(),
                    cat,
                    random.choice(REGIONS),
                    f"{sales_amount:.2f}",
                    units,
                    random.choice(CUSTOMER_SEGMENTS),
                ]
            )

    print(f"Wrote {rows} rows to {out_path}")


if __name__ == "__main__":
    main()
