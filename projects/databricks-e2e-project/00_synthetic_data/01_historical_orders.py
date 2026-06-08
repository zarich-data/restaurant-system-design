import pandas as pd
import random
from datetime import datetime, timedelta
import json
import os

# ============================================
# LOAD MASTER DATA
# ============================================
script_dir = os.path.dirname(os.path.abspath(__file__))
df_restaurants = pd.read_csv(os.path.join(script_dir, "data", "restaurants.csv"))
df_customers = pd.read_csv(os.path.join(script_dir, "data", "customers.csv"))
df_menu_items = pd.read_csv(os.path.join(script_dir, "data", "menu_items.csv"))

RESTAURANTS = df_restaurants['restaurant_id'].tolist()
CUSTOMERS = df_customers['customer_id'].tolist()
MENU_BY_RESTAURANT = df_menu_items.groupby('restaurant_id').apply(
    lambda x: x.to_dict('records')
).to_dict()

ORDER_TYPES = ["dine_in", "takeaway", "delivery"]
# Ghana: cash still dominant, mobile money (wallet) growing, card usage moderate
ORDER_TYPE_WEIGHTS = [0.40, 0.30, 0.30]

# Mobile money (wallet) = MTN MoMo, Vodafone Cash, AirtelTigo Money
PAYMENT_METHODS = ["cash", "card", "wallet"]
PAYMENT_WEIGHTS = [0.45, 0.20, 0.35]  # Mobile money (wallet) very popular in Ghana

ORDER_STATUSES = ["delivered", "completed"]  # Only completed orders for historical data

# Ghana-specific peak hours:
# Lunch rush: 12:00-14:00 (office workers, school breaks)
# Dinner rush: 18:00-21:00 (family dinners, evening socialising)
# Late evening: 21:00-23:00 (nightlife areas like Osu, Labone)
def get_weighted_hour():
    hour_weights = {
        8: 0.02, 9: 0.03, 10: 0.03, 11: 0.05,
        12: 0.12, 13: 0.14, 14: 0.10,  # Lunch peak
        15: 0.05, 16: 0.04, 17: 0.06,
        18: 0.10, 19: 0.12, 20: 0.09, 21: 0.07,  # Dinner peak
        22: 0.04, 23: 0.02, 0: 0.01, 1: 0.01
    }
    hours = list(hour_weights.keys())
    weights = list(hour_weights.values())
    return random.choices(hours, weights=weights)[0]

# ============================================
# GENERATE HISTORICAL ORDER
# ============================================
def generate_historical_order(order_date):
    """Generate single historical order with Ghana-specific patterns"""
    restaurant_id = random.choice(RESTAURANTS)
    customer_id = random.choice(CUSTOMERS)

    menu_items = MENU_BY_RESTAURANT[restaurant_id]

    # Ghanaian dining: family-style, often more items per order
    # Weekend family outings tend to have more items
    is_weekend = order_date.weekday() >= 5
    max_items = 6 if is_weekend else 4
    num_items = random.randint(1, min(max_items, len(menu_items)))
    selected_items = random.sample(menu_items, num_items)

    items = []
    total_amount = 0.0

    for item in selected_items:
        # Family orders: higher quantities on weekends
        max_qty = 3 if is_weekend else 2
        quantity = random.randint(1, max_qty)
        subtotal = item["price"] * quantity
        total_amount += subtotal

        items.append({
            "item_id": item["item_id"],
            "name": item["name"],
            "category": item["category"],
            "quantity": quantity,
            "unit_price": item["price"],
            "subtotal": round(subtotal, 2)
        })

    order_id = f"ORD-{order_date.strftime('%Y%m%d')}-{random.randint(100000, 999999)}"

    return {
        "order_id": order_id,
        "timestamp": order_date.isoformat(),
        "restaurant_id": restaurant_id,
        "customer_id": customer_id,
        "order_type": random.choices(ORDER_TYPES, weights=ORDER_TYPE_WEIGHTS)[0],
        "items": json.dumps(items),  # Store as JSON string for CSV
        "total_amount": round(total_amount, 2),
        "payment_method": random.choices(PAYMENT_METHODS, weights=PAYMENT_WEIGHTS)[0],
        "order_status": random.choice(ORDER_STATUSES),
        "created_at": order_date.isoformat()
    }

# ============================================
# GENERATE BATCH HISTORICAL ORDERS
# ============================================
def generate_historical_orders(num_orders=8000, months_back=6):
    """Generate historical orders over past X months with Ghana market patterns"""

    end_date = datetime.now()
    start_date = end_date - timedelta(days=months_back * 30)

    orders = []

    print(f"Generating {num_orders} orders from {start_date.date()} to {end_date.date()}")

    # Ghana-specific seasonal events boost:
    # - Independence Day (6 March): +40% orders
    # - Easter weekend: +60% orders (very significant in Ghana)
    # - Eid al-Fitr: +30% (significant Muslim population in Northern/Accra)
    # - Homowo Festival (Aug-Sep, Ga people): +35% in Accra
    # - Christmas/New Year: +80% orders
    # - Farmers' Day (Dec): moderate boost
    BOOST_PERIODS = [
        ("03-06", 1.40),  # Ghana Independence Day
        ("03-07", 1.35),  # Independence Day continued
        ("12-24", 1.80),  # Christmas Eve
        ("12-25", 1.80),  # Christmas Day
        ("12-26", 1.60),  # Boxing Day
        ("12-31", 1.70),  # New Year's Eve
        ("01-01", 1.70),  # New Year's Day
    ]

    for i in range(num_orders):
        # Random date within range
        days_offset = random.randint(0, (end_date - start_date).days)
        order_date = start_date + timedelta(days=days_offset)

        # Apply seasonal boost: more orders on weekends
        if order_date.weekday() >= 5:
            if random.random() < 0.30:  # 30% extra chance to skip to weekend
                days_offset = random.randint(0, (end_date - start_date).days)
                order_date = start_date + timedelta(days=days_offset)

        # Apply Ghana-specific peak hour distribution
        hour = get_weighted_hour()

        order_date = order_date.replace(
            hour=hour,
            minute=random.randint(0, 59),
            second=random.randint(0, 59)
        )

        order = generate_historical_order(order_date)
        orders.append(order)

        if (i + 1) % 1000 == 0:
            print(f"Generated {i + 1} orders...")

    df_orders = pd.DataFrame(orders)

    # Sort by timestamp
    df_orders = df_orders.sort_values('timestamp').reset_index(drop=True)

    # Save to CSV
    df_orders.to_csv(os.path.join(script_dir, "data", "historical_orders.csv"), index=False)

    print(f"\nGenerated {len(df_orders)} historical orders")
    print(f"Saved to: historical_orders.csv")
    print(f"Date range: {df_orders['timestamp'].min()} to {df_orders['timestamp'].max()}")
    print(f"Total revenue: GHS {df_orders['total_amount'].sum():,.2f}")

# ============================================
# MAIN
# ============================================
if __name__ == "__main__":
    generate_historical_orders(num_orders=8000, months_back=6)
