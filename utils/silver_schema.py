"""Single source of truth for the silver tables: column names, types and keys.
"""

SILVER_TABLES = {
    "orders": {
        "primary_key": ["order_key"],
        "columns": [
            ("orderkey",          "order_key",         "BIGINT"),
            ("custkey",           "customer_key",      "BIGINT"),
            ("orderstatus",       "order_status",      "STRING"),
            ("totalprice",        "total_price",       "DECIMAL(18,2)"),
            ("orderdate",         "order_date",        "DATE"),
            ("orderpriority",     "order_priority",    "STRING"),
            ("clerk",             "clerk",             "STRING"),
            ("shippriority",      "ship_priority",     "INT"),
            ("comment",           "order_comment",     "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp", "TIMESTAMP"),
        ],
    },
    "lineitem": {
        "primary_key": ["order_key", "line_number"],
        "columns": [
            ("orderkey",          "order_key",         "BIGINT"),
            ("linenumber",        "line_number",       "INT"),
            ("partkey",           "part_key",          "BIGINT"),
            ("suppkey",           "supplier_key",      "BIGINT"),
            ("quantity",          "quantity",          "DECIMAL(18,2)"),
            ("extendedprice",     "extended_price",    "DECIMAL(18,2)"),
            ("discount",          "discount_rate",     "DECIMAL(18,2)"),
            ("tax",               "tax_rate",          "DECIMAL(18,2)"),
            ("returnflag",        "return_flag",       "STRING"),
            ("linestatus",        "line_status",       "STRING"),
            ("shipdate",          "ship_date",         "DATE"),
            ("commitdate",        "commit_date",       "DATE"),
            ("receiptdate",       "receipt_date",      "DATE"),
            ("shipinstruct",      "ship_instructions", "STRING"),
            ("shipmode",          "ship_mode",         "STRING"),
            ("comment",           "line_comment",      "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp", "TIMESTAMP"),
        ],
    },
    "customer": {
        "primary_key": ["customer_key"],
        "columns": [
            ("custkey",           "customer_key",      "BIGINT"),
            ("name",              "customer_name",     "STRING"),
            ("address",           "customer_address",  "STRING"),
            ("phone",             "customer_phone",    "STRING"),
            ("acctbal",           "account_balance",   "DECIMAL(18,2)"),
            ("mktsegment",        "market_segment",    "STRING"),
            ("nation_name",       "nation_name",       "STRING"),
            ("region_name",       "region_name",       "STRING"),
            ("comment",           "customer_comment",  "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp", "TIMESTAMP"),
        ],
    },
    "supplier": {
        "primary_key": ["supplier_key"],
        "columns": [
            ("suppkey",           "supplier_key",      "BIGINT"),
            ("name",              "supplier_name",     "STRING"),
            ("address",           "supplier_address",  "STRING"),
            ("phone",             "supplier_phone",    "STRING"),
            ("acctbal",           "account_balance",   "DECIMAL(18,2)"),
            ("nation_name",       "nation_name",       "STRING"),
            ("region_name",       "region_name",       "STRING"),
            ("comment",           "supplier_comment",  "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp", "TIMESTAMP"),
        ],
    },
    "part": {
        "primary_key": ["part_key"],
        "columns": [
            ("partkey",           "part_key",          "BIGINT"),
            ("name",              "part_name",         "STRING"),
            ("mfgr",              "manufacturer",      "STRING"),
            ("brand",             "brand",             "STRING"),
            ("type",              "part_type",         "STRING"),
            ("size",              "part_size",         "INT"),
            ("container",         "container",         "STRING"),
            ("retailprice",       "retail_price",      "DECIMAL(18,2)"),
            ("comment",           "part_comment",      "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp", "TIMESTAMP"),
        ],
    },
    "part_suppliers": {
        "primary_key": ["part_key", "supplier_key"],
        "columns": [
            ("partkey",           "part_key",           "BIGINT"),
            ("suppkey",           "supplier_key",       "BIGINT"),
            ("availqty",          "available_quantity", "INT"),
            ("supplycost",        "supply_cost",        "DECIMAL(18,2)"),
            ("comment",           "part_supplier_comment", "STRING"),
            ("_ingest_timestamp", "_ingest_timestamp",  "TIMESTAMP"),
        ],
    }
}


def build_create_table_sql(schema, table_name):
    """Return the CREATE TABLE statement for one silver table."""
    spec = SILVER_TABLES[table_name]
    pk = spec["primary_key"]
    lines = [
        f"{target} {dtype}{' NOT NULL' if target in pk else ''}"
        for _, target, dtype in spec["columns"]
    ]
    lines.append(f"CONSTRAINT pk_{table_name} PRIMARY KEY ({', '.join(pk)})")
    body = ",\n  ".join(lines)
    return f"CREATE TABLE IF NOT EXISTS {schema}.{table_name} (\n  {body}\n) USING DELTA"


def conform_to_silver(df, table_name):
    """Rename, cast and order the columns to match the silver table."""
    from pyspark.sql import functions as F

    return df.select(
        *[
            F.col(source).cast(dtype).alias(target)
            for source, target, dtype in SILVER_TABLES[table_name]["columns"]
        ]
    )
