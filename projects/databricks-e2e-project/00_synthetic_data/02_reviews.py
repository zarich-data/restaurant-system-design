import pandas as pd
import random
import os
import time
from datetime import datetime, timedelta
import json


# ============================================
# LOAD HISTORICAL ORDERS
# ============================================
script_dir = os.path.dirname(os.path.abspath(__file__))
df_orders = pd.read_csv(os.path.join(script_dir, "data", "historical_orders.csv"))

# ============================================
# REVIEW TEMPLATES (Ghana-localised language and references)
# ============================================
REVIEW_TEMPLATES = {
    5: [
        "Absolutely delicious {dishes}! The {highlight} was cooked to perfection. Fresh ingredients and authentic Ghanaian flavours. Highly recommend!",
        "Outstanding experience! The {dishes} exceeded all expectations. {highlight} was the star of the meal. Will definitely order again!",
        "Best Ghanaian food in Accra! {dishes} were incredible. {highlight} had the perfect balance of spices and flavour. Five stars!",
        "Exceptional quality! Ordered {dishes} and everything was delicious. The {highlight} reminded me of home cooking. Perfect!",
        "Ei! This place is something else. {dishes} were all fantastic. {highlight} was particularly memorable. Can't wait to order again!",
        "Hands down the best {highlight} I have ever had! {dishes} were all prepared beautifully. Fresh, hot and full of flavour!",
        "Incredible meal! {dishes} arrived hot and fresh. The {highlight} was absolutely divine. Highly satisfied!",
        "Perfect in every way! {dishes} were all excellent. {highlight} stood out with its rich, authentic Ghanaian taste. My family loved it!",
        "This is real Ghanaian chop! {dishes} were spot on. {highlight} tasted exactly like my grandmother used to make. Brilliant!",
        "Charley I enjoy this place! {dishes} were all on point. {highlight} was superb. Service was fast and friendly too!",
    ],
    4: [
        "Really good {dishes}! The {highlight} was delicious. Slight delay in delivery but food quality made up for it.",
        "Great food overall. {dishes} were tasty, especially the {highlight}. Would order again!",
        "Enjoyed the {dishes}! {highlight} was very good. Portion sizes were generous. Recommend to everyone!",
        "Solid experience. {dishes} were well-prepared. {highlight} had great flavour. Minor issues with packaging.",
        "Very satisfied! {dishes} were fresh and flavourful. {highlight} was the standout dish. Good value for money.",
        "Good quality food. {dishes} were nicely done. {highlight} could have been slightly hotter but still very good!",
        "Pleasant meal! {dishes} arrived warm. {highlight} was tasty though presentation could be better. Would order again.",
        "Good chop! {dishes} were well seasoned. {highlight} was done properly. Delivery rider was also very polite.",
    ],
    3: [
        "Decent food but nothing special. {dishes} were okay. {highlight} lacked the punch I expected for this price.",
        "Average experience. {dishes} were fine but {highlight} was a bit bland. Room for improvement.",
        "Mixed feelings. {dishes} were acceptable. {highlight} was decent but portion was small for the price.",
        "It was okay. {dishes} arrived lukewarm. {highlight} tasted fine but could be better. Seen better in Kumasi.",
        "Not bad, not great. {dishes} were edible. {highlight} needed more seasoning. Disappointed honestly.",
        "Mediocre. {dishes} were fine but forgettable. {highlight} did not stand out. Expected more authentic taste.",
    ],
    2: [
        "Disappointed with {dishes}. {highlight} was cold when it arrived. Not worth the money at all.",
        "Below expectations. {dishes} were underwhelming. {highlight} was overcooked and dry. Very unhappy.",
        "Not good. {dishes} arrived late and cold. {highlight} had barely any flavour. Poor quality for the price.",
        "Unsatisfactory. {dishes} were not fresh. {highlight} tasted reheated. Won't order again from this branch.",
        "Poor experience. {dishes} were disappointing. {highlight} had a strange taste. Very unhappy with this order.",
        "Expected better. {dishes} were subpar. {highlight} was too oily and greasy. This is not how Ghanaian food should taste.",
    ],
    1: [
        "Terrible experience! {dishes} were all inedible. {highlight} was completely burnt. Waste of my cedis!",
        "Absolutely horrible! {dishes} arrived ice cold after 2 hour delay. {highlight} was spoiled. Disgusting!",
        "Worst food ever! {dishes} were all wrong. {highlight} made me sick. Never ordering from here again!",
        "Disaster! {dishes} were all stale. {highlight} had a very bad smell. Completely unacceptable service!",
        "Appalling quality! {dishes} were swimming in oil. {highlight} was raw inside. This is a health hazard!",
        "Shocking! {dishes} bore no resemblance to the menu. {highlight} was inedible. I want a full refund!",
    ]
}


# ============================================
# HELPER FUNCTIONS
# ============================================
def extract_items_from_order(items_json):
    """Extract item names from order JSON"""
    items = json.loads(items_json)
    return [item['name'] for item in items]

def format_dishes(dishes_list):
    """Format dish names for review text"""
    if len(dishes_list) == 1:
        return dishes_list[0]
    elif len(dishes_list) == 2:
        return f"{dishes_list[0]} and {dishes_list[1]}"
    else:
        return f"{', '.join(dishes_list[:-1])}, and {dishes_list[-1]}"

def generate_review_text(rating, dishes_list):
    """Generate review text based on rating and dishes"""
    template = random.choice(REVIEW_TEMPLATES[rating])

    dishes_formatted = format_dishes(dishes_list)
    highlight = random.choice(dishes_list)

    review = template.format(
        dishes=dishes_formatted,
        highlight=highlight
    )

    return review.replace(',', ' ')

# ============================================
# GENERATE REVIEWS
# ============================================
def generate_customer_reviews(review_percentage=0.35):
    """Generate reviews from historical orders"""

    reviews = []

    # Rating distribution - Ghana restaurant market:
    # Ghanaian customers tend to leave reviews mainly when very happy or very unhappy
    rating_weights = {
        5: 0.50,
        4: 0.25,
        3: 0.12,
        2: 0.08,
        1: 0.05
    }

    ratings_pool = []
    for rating, weight in rating_weights.items():
        ratings_pool.extend([rating] * int(weight * 100))

    print(f"\nGenerating reviews from {len(df_orders)} orders...")
    print(f"Target: {review_percentage*100}% of orders will have reviews\n")

    for idx, order in df_orders.iterrows():
        # Only specified % of orders get reviews
        if random.random() > review_percentage:
            continue

        # Extract dishes from order
        dishes = extract_items_from_order(order['items'])

        # Assign rating
        rating = random.choice(ratings_pool)

        # Generate review text
        review_text = generate_review_text(rating, dishes)

        # Review date: 1-7 days after order (Ghanaians often review next day or same week)
        order_date = datetime.fromisoformat(order['timestamp'])
        review_ts = order_date + timedelta(days=random.randint(1, 7))

        # Generate review ID
        review_id = f"REV-{len(reviews) + 1:06d}"

        review = {
            "review_id": review_id,
            "order_id": order['order_id'],
            "customer_id": order['customer_id'],
            "restaurant_id": order['restaurant_id'],
            "review_text": review_text,
            "rating": rating,
            "review_timestamp": review_ts.isoformat()
        }

        reviews.append(review)

        if len(reviews) % 100 == 0:
            print(f"Generated {len(reviews)} reviews...")

    df_reviews = pd.DataFrame(reviews)
    df_reviews = df_reviews.sort_values('review_timestamp').reset_index(drop=True)
    df_reviews.to_csv(os.path.join(script_dir, "data", "customer_reviews.csv"), index=False)

    # Statistics
    print(f"\n" + "="*60)
    print(f"GENERATION COMPLETE")
    print("="*60)
    print(f"Total reviews: {len(df_reviews)}")
    print(f"Saved to: customer_reviews.csv")
    print(f"\nRating Distribution:")
    print(df_reviews['rating'].value_counts().sort_index())
    print(f"Date range: {df_reviews['review_timestamp'].min()} to {df_reviews['review_timestamp'].max()}")

# ============================================
# MAIN
# ============================================
if __name__ == "__main__":
    generate_customer_reviews(review_percentage=0.01)
