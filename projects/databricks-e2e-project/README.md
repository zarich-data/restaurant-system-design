## Databricks Project — Ghana Restaurant Analytics (ML / Analytics)

A full end-to-end Databricks restaurant analytics project localised for the **Ghanaian market**.

This is a Ghana-market adaptation of a Databricks masterclass project. It preserves the full architecture, pipeline structure, data models, and dashboard design of the original, while replacing all UAE-specific data with realistic Ghanaian equivalents.

---

### Architecture

```
Azure SQL Database (Source)          Azure Event Hub (Streaming)
   └── Lakeflow Connect CDC               └── Kafka-compatible stream
         │                                        │
         ▼                                        ▼
   01_bronze (Delta Lake)            01_bronze.orders (streaming)
         │
         ▼
   02_silver (Spark Declarative Pipelines)
   ├── fact_orders
   ├── fact_order_items
   └── fact_reviews  ← ai_query() sentiment analysis
         │
         ▼
   03_gold (Materialized Views)
   ├── d_sales_summary
   ├── d_customer_360
   └── d_restaurant_reviews
         │
         ▼
   Databricks Dashboard
   ├── Restaurant Chain Performance
   └── Review Insights
```

---

### Ghana Market Context

| Dimension | Details |
|---|---|
| **Currency** | Ghana Cedis (GHS) |
| **Restaurants** | 5 branches of Papaye Fast Foods across Accra (×3), Kumasi, Takoradi |
| **Cities** | Accra (45%), Kumasi (25%), Takoradi (12%), Cape Coast (6%), Tamale (5%), Ho (4%), Koforidua (3%) |
| **Payment methods** | Cash (45%), Mobile Money/Wallet (35%), Card (20%) |
| **Order types** | Dine-in (40%), Takeaway (30%), Delivery (30%) |
| **Peak hours** | Lunch 12:00–14:00, Dinner 18:00–21:00 |
| **Loyalty tiers** | Bronze (<GHS 500), Silver (GHS 500–1,999), Gold (GHS 2,000–4,999), Platinum (GHS 5,000+) |

---

### Folder Structure

```
projects/databricks-e2e-project/
├── 00_synthetic_data/
│   ├── 00_sql_db.py            # Restaurants, menu items, customers
│   ├── 01_historical_orders.py # Historical orders with Ghana seasonal patterns
│   ├── 02_reviews.py           # Customer reviews with Ghana-localised language
│   ├── 03_run.py               # Orchestration runner
│   ├── 04_eventhub_orders.py   # Real-time streaming order generator
│   ├── data/                   # Generated CSVs
│   └── sql/
│       ├── azuresqldatabase_setup.sql
│       ├── silver_schemas.md
│       └── gold_schemas.md
├── 01_pipelines/
│   ├── pipeline_ingest_eventhub.py         # Bronze: Event Hub ingestion
│   └── pipeline_bronze_to_gold/
│       ├── silver/
│       │   ├── fact_orders.py
│       │   ├── fact_order_items.py
│       │   └── fact_reviews.sql            # AI-powered sentiment analysis
│       └── gold/
│           ├── d_sales_summary.py
│           ├── d_customer_360.py
│           └── d_restaurant_reviews.py
├── dashboard_metrics.md
├── commands_used.md
└── README.md
```

---

### Setup

#### 1. Install dependencies
```bash
pip install -r requirements.txt
```

#### 2. Configure environment
```bash
cp .env.example .env
# Fill in EVENTHUB_CONNECTION_STRING and EVENTHUB_NAME
```

#### 3. Generate synthetic data
```bash
cd projects/databricks-e2e-project/00_synthetic_data
python 03_run.py
```

#### 4. Load CSVs into Azure SQL Database
Run `sql/azuresqldatabase_setup.sql` against your Azure SQL instance, then bulk-load the generated CSVs.

#### 5. Configure Lakeflow Connect
Set up a Lakeflow Connect pipeline targeting the Azure SQL Database.  
Refer to `commands_used.md` for the Databricks CLI commands.

#### 6. Deploy Spark Declarative Pipelines
Upload the `01_pipelines/` folder to your Databricks workspace and create the pipeline referencing your Unity Catalog.

#### 7. Real-time streaming (optional)
```bash
python 04_eventhub_orders.py
```

---

Refer to `commands_used.md` for ad-hoc SQL and Bash commands used throughout the project.
