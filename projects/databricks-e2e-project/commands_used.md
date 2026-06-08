#### Add `Minimal Compute Policy` To Lakeflow Connect Ingestion Gateway Pipeline
```bash
databricks pipelines list-pipelines --output json

databricks pipelines update pipeline_id --json '{
  "name": "gw_ingestion_silver",
  "catalog": "ws_ghanarestaurant",
  "schema": "00_landing",
  "gateway_definition": {
    "connection_name": "conn_ghanarestaurantops",
    "gateway_storage_catalog": "ws_ghanarestaurant",
    "gateway_storage_schema": "00_landing",
    "gateway_storage_name": "gw_ingestion_silver"
  },
  "clusters": [
    {
      "label": "default",
      "policy_id": "000ED73F24A01A46",
      "apply_policy_default_values": true
    }
  ],
  "continuous": true
}'
```

#### CDC Changes (Example Updates)
```sql
-- Update customer city
UPDATE customers
SET city='Kumasi'
WHERE customer_id='CUST-10000';

-- Insert new menu item
INSERT INTO dbo.menu_items (restaurant_id, item_id, name, category, price, ingredients, is_vegetarian, spice_level)
VALUES ('REST-ACC-001','ITEM-999','Kelewele Special','Starter',18.50,'Ripe Plantain, Ginger, Chilli, Spices',1,'Hot');
```

### SDP Event Log
```sql
SELECT
  timestamp,
  details:flow_definition.output_dataset,
  details:flow_progress.status,
  details:planning_information
FROM event_log(TABLE(`03_gold`.d_customer_360))
WHERE details:planning_information IS NOT NULL
ORDER BY timestamp DESC
LIMIT 10;
```

### Useful Analytical Queries

#### Top selling items by revenue (GHS)
```sql
SELECT
  item_name,
  category,
  SUM(subtotal) AS total_revenue_ghs,
  SUM(quantity) AS total_qty_sold
FROM `02_silver`.fact_order_items
GROUP BY item_name, category
ORDER BY total_revenue_ghs DESC
LIMIT 20;
```

#### Revenue by city (via restaurant join)
```sql
SELECT
  r.city,
  SUM(o.total_amount) AS total_revenue_ghs,
  COUNT(DISTINCT o.order_id) AS total_orders
FROM `02_silver`.fact_orders o
JOIN `01_bronze`.restaurants r ON o.restaurant_id = r.restaurant_id
GROUP BY r.city
ORDER BY total_revenue_ghs DESC;
```

#### Payment method breakdown
```sql
SELECT
  payment_method,
  COUNT(*) AS order_count,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS pct
FROM `02_silver`.fact_orders
GROUP BY payment_method
ORDER BY order_count DESC;
-- Expected: cash ~45%, wallet (mobile money) ~35%, card ~20%
```

#### At-risk customers (no order in 90+ days)
```sql
SELECT COUNT(*) AS at_risk_customers
FROM `03_gold`.d_customer_360
WHERE is_at_risk = TRUE;
```

#### Weekend vs weekday order volumes
```sql
SELECT
  is_weekend,
  COUNT(DISTINCT order_id) AS total_orders,
  AVG(total_amount) AS avg_order_value_ghs
FROM `02_silver`.fact_orders
GROUP BY is_weekend;
```
