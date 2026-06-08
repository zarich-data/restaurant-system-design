import pandas as pd
import random
import os
from faker import Faker

fake = Faker(['en_GB'])

# ============================================
# RESTAURANTS
# ============================================
def generate_restaurants():
    restaurants_data = [
        {
            "restaurant_id": "REST-ACC-001",
            "name": "Papaye Fast Foods - Osu",
            "city": "Accra",
            "country": "Ghana",
            "address": "Oxford Street, Osu, Accra",
            "opening_date": "2023-01-15",
            "phone": "+233-30-276-1234"
        },
        {
            "restaurant_id": "REST-ACC-002",
            "name": "Papaye Fast Foods - Accra Mall",
            "city": "Accra",
            "country": "Ghana",
            "address": "Accra Mall, Spintex Road, Accra",
            "opening_date": "2023-06-20",
            "phone": "+233-30-276-2345"
        },
        {
            "restaurant_id": "REST-ACC-003",
            "name": "Papaye Fast Foods - Airport City",
            "city": "Accra",
            "country": "Ghana",
            "address": "Liberation Road, Airport City, Accra",
            "opening_date": "2024-03-10",
            "phone": "+233-30-276-3456"
        },
        {
            "restaurant_id": "REST-KSI-001",
            "name": "Papaye Fast Foods - Kumasi Adum",
            "city": "Kumasi",
            "country": "Ghana",
            "address": "Adum Commercial Area, Kumasi",
            "opening_date": "2023-09-05",
            "phone": "+233-32-202-4567"
        },
        {
            "restaurant_id": "REST-TKD-001",
            "name": "Papaye Fast Foods - Takoradi",
            "city": "Takoradi",
            "country": "Ghana",
            "address": "Market Circle, Takoradi, Western Region",
            "opening_date": "2024-02-14",
            "phone": "+233-31-202-5678"
        }
    ]

    df_restaurants = pd.DataFrame(restaurants_data)
    return df_restaurants

# ============================================
# MENU ITEMS (Master List)
# ============================================
def generate_menu_items():
    master_menu = [
        # Starters & Small Chops
        {"item_id": "ITEM-101", "name": "Kelewele (Spiced Fried Plantain)", "category": "Starter", "price": 15.00, "ingredients": "Ripe Plantain, Ginger, Chilli, Spices", "is_vegetarian": True, "spice_level": "Hot"},
        {"item_id": "ITEM-102", "name": "Yam Chips & Shito", "category": "Starter", "price": 18.00, "ingredients": "Yam, Shito Pepper Sauce, Oil", "is_vegetarian": True, "spice_level": "Medium"},
        {"item_id": "ITEM-103", "name": "Spring Rolls (4 pcs)", "category": "Starter", "price": 22.00, "ingredients": "Cabbage, Carrot, Chicken, Pastry", "is_vegetarian": False, "spice_level": "Mild"},
        {"item_id": "ITEM-104", "name": "Fried Yam & Pepper", "category": "Starter", "price": 16.00, "ingredients": "Yam, Red Pepper, Onion, Oil", "is_vegetarian": True, "spice_level": "Medium"},
        {"item_id": "ITEM-105", "name": "Grilled Tilapia Starter", "category": "Starter", "price": 45.00, "ingredients": "Tilapia, Spices, Lemon, Tomato", "is_vegetarian": False, "spice_level": "Medium"},

        # Main Course - Rice Dishes
        {"item_id": "ITEM-201", "name": "Jollof Rice & Chicken", "category": "Main Course", "price": 55.00, "ingredients": "Long Grain Rice, Tomato, Onion, Whole Chicken", "is_vegetarian": False, "spice_level": "Medium"},
        {"item_id": "ITEM-202", "name": "Waakye & Fish", "category": "Main Course", "price": 45.00, "ingredients": "Rice, Black-eyed Peas, Dried Fish, Shito", "is_vegetarian": False, "spice_level": "Medium"},
        {"item_id": "ITEM-203", "name": "Fried Rice & Chicken", "category": "Main Course", "price": 58.00, "ingredients": "Long Grain Rice, Vegetables, Chicken, Soy Sauce", "is_vegetarian": False, "spice_level": "Mild"},
        {"item_id": "ITEM-204", "name": "Jollof Rice & Beef", "category": "Main Course", "price": 60.00, "ingredients": "Long Grain Rice, Tomato, Onion, Beef", "is_vegetarian": False, "spice_level": "Medium"},
        {"item_id": "ITEM-205", "name": "Red Red (Bean Stew & Plantain)", "category": "Main Course", "price": 38.00, "ingredients": "Black-eyed Peas, Palm Oil, Plantain, Onion", "is_vegetarian": True, "spice_level": "Mild"},

        # Main Course - Traditional
        {"item_id": "ITEM-301", "name": "Fufu & Light Soup", "category": "Main Course", "price": 65.00, "ingredients": "Cassava, Plantain, Tomato, Pepper, Chicken", "is_vegetarian": False, "spice_level": "Hot"},
        {"item_id": "ITEM-302", "name": "Fufu & Goat Soup", "category": "Main Course", "price": 75.00, "ingredients": "Cassava, Plantain, Goat Meat, Tomato, Pepper", "is_vegetarian": False, "spice_level": "Hot"},
        {"item_id": "ITEM-303", "name": "Banku & Tilapia", "category": "Main Course", "price": 70.00, "ingredients": "Fermented Corn, Cassava Dough, Whole Tilapia, Pepper", "is_vegetarian": False, "spice_level": "Hot"},
        {"item_id": "ITEM-304", "name": "Kenkey & Fried Fish", "category": "Main Course", "price": 40.00, "ingredients": "Fermented Corn, Fried Fish, Pepper Sauce, Onion", "is_vegetarian": False, "spice_level": "Hot"},
        {"item_id": "ITEM-305", "name": "Tuo Zaafi & Soup", "category": "Main Course", "price": 50.00, "ingredients": "Millet, Maize, Ayoyo Soup, Dried Fish", "is_vegetarian": False, "spice_level": "Medium"},

        # Sides
        {"item_id": "ITEM-401", "name": "Boiled Plantain", "category": "Side", "price": 10.00, "ingredients": "Plantain, Salt", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-402", "name": "Fried Plantain", "category": "Side", "price": 12.00, "ingredients": "Ripe Plantain, Oil", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-403", "name": "Coleslaw", "category": "Side", "price": 8.00, "ingredients": "Cabbage, Carrot, Mayonnaise", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-404", "name": "Ampesi (Boiled Yam & Kontomire)", "category": "Side", "price": 20.00, "ingredients": "Yam, Cocoyam Leaves, Smoked Fish", "is_vegetarian": False, "spice_level": "Mild"},
        {"item_id": "ITEM-405", "name": "Steamed Rice", "category": "Side", "price": 12.00, "ingredients": "Long Grain Rice", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-406", "name": "Eba (Cassava Flour Dumpling)", "category": "Side", "price": 10.00, "ingredients": "Cassava Flour, Hot Water", "is_vegetarian": True, "spice_level": "None"},

        # Desserts & Snacks
        {"item_id": "ITEM-501", "name": "FanIce Vanilla", "category": "Dessert", "price": 5.00, "ingredients": "Milk, Sugar, Vanilla, Ice", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-502", "name": "FanIce Chocolate", "category": "Dessert", "price": 5.00, "ingredients": "Milk, Sugar, Cocoa, Ice", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-503", "name": "Chin Chin", "category": "Dessert", "price": 10.00, "ingredients": "Flour, Sugar, Coconut, Egg", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-504", "name": "Bofrot (Puff Puff)", "category": "Dessert", "price": 8.00, "ingredients": "Flour, Sugar, Yeast, Nutmeg", "is_vegetarian": True, "spice_level": "None"},

        # Beverages
        {"item_id": "ITEM-601", "name": "Sobolo (Hibiscus Drink)", "category": "Beverage", "price": 12.00, "ingredients": "Hibiscus Petals, Ginger, Sugar, Water", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-602", "name": "Fresh Coconut Juice", "category": "Beverage", "price": 15.00, "ingredients": "Fresh Coconut", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-603", "name": "Club Beer (Bottle)", "category": "Beverage", "price": 20.00, "ingredients": "Water, Barley, Hops, Yeast", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-604", "name": "Malt Drink (Malta Guinness)", "category": "Beverage", "price": 10.00, "ingredients": "Malted Barley, Water, Hops", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-605", "name": "Asana (Fermented Maize Drink)", "category": "Beverage", "price": 8.00, "ingredients": "Fermented Maize, Sugar, Lemon", "is_vegetarian": True, "spice_level": "None"},
        {"item_id": "ITEM-606", "name": "Fresh Fruit Juice (Pineapple)", "category": "Beverage", "price": 18.00, "ingredients": "Pineapple, Ginger, Water", "is_vegetarian": True, "spice_level": "None"},
    ]

    # ============================================
    # RESTAURANT MENU ITEMS
    # ============================================
    menu_items_data = []
    restaurants_data = generate_restaurants().to_dict('records')

    df_menu_items = pd.DataFrame(menu_items_data)
    for restaurant in restaurants_data:
        rest_id = restaurant["restaurant_id"]

        for item in master_menu:
            price_multiplier = random.uniform(0.95, 1.10)

            menu_items_data.append({
                "restaurant_id": rest_id,
                "item_id": item["item_id"],
                "name": item["name"],
                "category": item["category"],
                "price": round(item["price"] * price_multiplier, 2),
                "ingredients": item["ingredients"],
                "is_vegetarian": item["is_vegetarian"],
                "spice_level": item["spice_level"]
            })

    df_menu_items = pd.DataFrame(menu_items_data)
    return df_menu_items

# ============================================
# CUSTOMERS
# ============================================
def generate_customers(n=500):
    customers = []

    ghanaian_first_names = [
        "Kwame", "Ama", "Kofi", "Abena", "Kweku", "Akosua", "Yaw", "Adwoa",
        "Kwabena", "Afia", "Kojo", "Araba", "Kwasi", "Adjoa", "Kweku", "Esi",
        "Nana", "Addo", "Mensah", "Asante", "Boateng", "Owusu", "Agyei",
        "Osei", "Darko", "Bonsu", "Amponsah", "Frimpong", "Antwi", "Baffour",
        "Serwaa", "Adomako", "Gyasi", "Ofori", "Acheampong", "Barimah",
        "Emmanuel", "Grace", "Samuel", "Josephine", "Richard", "Comfort",
        "Daniel", "Priscilla", "George", "Cynthia", "Benjamin", "Felicia"
    ]

    ghanaian_last_names = [
        "Mensah", "Asante", "Boateng", "Owusu", "Agyei", "Osei", "Darko",
        "Bonsu", "Amponsah", "Frimpong", "Antwi", "Baffour", "Adomako",
        "Gyasi", "Ofori", "Acheampong", "Barimah", "Appiah", "Quaye",
        "Nkrumah", "Opoku", "Asare", "Adjei", "Kumi", "Amoah", "Bekoe",
        "Aryee", "Tetteh", "Laryea", "Ankrah", "Addo", "Sarpong",
        "Obeng", "Ampofo", "Quartey", "Abbey", "Cobbina", "Forson",
        "Duah", "Afriyie", "Poku", "Twum", "Ennin", "Kyei", "Oteng"
    ]

    cities_weights = [
        ("Accra", 0.45),
        ("Kumasi", 0.25),
        ("Takoradi", 0.12),
        ("Cape Coast", 0.06),
        ("Tamale", 0.05),
        ("Ho", 0.04),
        ("Koforidua", 0.03),
    ]
    cities = [c for c, _ in cities_weights]
    weights = [w for _, w in cities_weights]

    for i in range(n):
        join_date = fake.date_between(start_date='-2y', end_date='today')
        first = random.choice(ghanaian_first_names)
        last = random.choice(ghanaian_last_names)

        customer = {
            "customer_id": f"CUST-{10000 + i}",
            "name": f"{first} {last}",
            "email": f"{first.lower()}.{last.lower()}{random.randint(1,99)}@gmail.com",
            "phone": f"+233-{random.randint(20,59)}-{random.randint(100,999)}-{random.randint(1000,9999)}",
            "city": random.choices(cities, weights=weights)[0],
            "join_date": join_date.strftime("%Y-%m-%d"),
        }
        customers.append(customer)

    return pd.DataFrame(customers)


def generate_data_for_sql_db():
    script_dir = os.path.dirname(os.path.abspath(__file__))

    df_restaurants = generate_restaurants()
    df_menu_items = generate_menu_items()
    df_customers = generate_customers(500)

    df_restaurants.to_csv(os.path.join(script_dir, "data", "restaurants.csv"), index=False)
    df_menu_items.to_csv(os.path.join(script_dir, "data", "menu_items.csv"), index=False)
    df_customers.to_csv(os.path.join(script_dir, "data", "customers.csv"), index=False)

    print(f"Generated {len(df_restaurants)} restaurants")
    print(f"Generated {len(df_menu_items)} menu items")
    print(f"Generated {len(df_customers)} customers")


if __name__ == "__main__":
    generate_data_for_sql_db()
