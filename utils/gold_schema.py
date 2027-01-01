GOLD_TABLES = {
    "dim_customer": {
        "primary_key": ["customer_sk"],
        "natural_key": ["customer_key"],
        "columns": [
            ("customer_sk",      "BIGINT"),
            ("customer_key",     "BIGINT"),
            ("customer_name",    "STRING"),
            ("customer_address", "STRING"),
            ("customer_phone",   "STRING"),
            ("account_balance",  "DECIMAL(18,2)"),
            ("market_segment",   "STRING"),
            ("nation_name",      "STRING"),
            ("region_name",      "STRING"),
            ("customer_comment", "STRING"),
            ("start_date",       "DATE"),
            ("end_date",         "DATE"),
            ("is_current",       "BOOLEAN"),
        ],
    },
    "dim_supplier": {
        "primary_key": ["supplier_sk"],
        "natural_key": ["supplier_key"],
        "columns": [
            ("supplier_sk",      "BIGINT"),
            ("supplier_key",     "BIGINT"),
            ("supplier_name",    "STRING"),
            ("supplier_address", "STRING"),
            ("supplier_phone",   "STRING"),
            ("account_balance",  "DECIMAL(18,2)"),
            ("nation_name",      "STRING"),
            ("region_name",      "STRING"),
            ("supplier_comment", "STRING"),
            ("start_date",       "DATE"),
            ("end_date",         "DATE"),
            ("is_current",       "BOOLEAN"),
        ],
    },
    "dim_product": {
        "primary_key": ["product_sk"],
        "natural_key": ["product_key"],
        "columns": [
            ("product_sk",      "BIGINT"),
            ("product_key",      "BIGINT"),
            ("part_name",       "STRING"),
            ("manufacturer",    "STRING"),
            ("brand",           "STRING"),
            ("part_type",       "STRING"),
            ("part_size",       "INT"),
            ("container",       "STRING"),
            ("retail_price",    "DECIMAL(18,2)"),
            ("product_comment", "STRING"),
            ("start_date",      "DATE"),
            ("end_date",        "DATE"),
            ("is_current",      "BOOLEAN"),
        ],
    },
    "dim_date": {
        "primary_key": ["date_key"],
        "columns": [
            ("date_key",     "INT"),      # e.g., 19980315
            ("full_date",    "DATE"),     # e.g., 1998-03-15
            ("year",         "INT"),      # 1998
            ("quarter",      "INT"),      # 1 to 4
            ("month",        "INT"),      # 1 to 12
            ("month_name",   "STRING"),   # March
            ("day_of_month", "INT"),      # 1 to 31
            ("day_of_week",  "INT"),      # 1 = Monday, 7 = Sunday
            ("day_name",     "STRING"),   # Sunday
            ("is_weekend",   "BOOLEAN"),  # true
        ],
    },
    "fact_sales": {
        "primary_key": ["order_key", "line_number"],
        "foreign_keys": {
            "customer_sk": "dim_customer(customer_sk)",
            "product_sk":  "dim_product(product_sk)",
            "supplier_sk": "dim_supplier(supplier_sk)",
            "order_date":  "dim_date(date_key)",
        },
        "columns": [
            ("order_key",      "BIGINT"),
            ("line_number",    "INT"),
            ("customer_sk",    "BIGINT"),
            ("product_sk",     "BIGINT"),
            ("supplier_sk",    "BIGINT"),
            ("order_date",     "INT"),           # Matches dim_date.date_key (YYYYMMDD)
            ("ship_date",      "DATE"),
            ("commit_date",    "DATE"),
            ("receipt_date",   "DATE"),
            ("order_status",   "STRING"),
            ("order_priority", "STRING"),
            ("ship_mode",      "STRING"),
            ("quantity",       "DECIMAL(18,2)"),
            ("extended_price", "DECIMAL(18,2)"),
            ("discount",       "DECIMAL(18,2)"),
            ("tax",            "DECIMAL(18,2)"),
            ("net_revenue",    "DECIMAL(18,2)"),
            ("gross_profit",   "DECIMAL(18,2)"),
        ],
    },
    "fact_inventory": {
        "primary_key": ["product_sk", "supplier_sk"],
        "foreign_keys": {
            "product_sk":  "dim_product(product_sk)",
            "supplier_sk": "dim_supplier(supplier_sk)",
        },
        "columns": [
            ("product_sk",            "BIGINT"),
            ("supplier_sk",           "BIGINT"),
            ("available_qty",         "INT"),
            ("supply_cost",           "DECIMAL(18,2)"),
            ("total_inventory_value", "DECIMAL(18,2)"),
        ],
    },
}
