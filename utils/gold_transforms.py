# Functions to construct dim and fact tables for star schema 
from utils.gold_schema import GOLD_TABLES
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

def apply_gold_schema(
     df: DataFrame,
     table_name: str ) -> DataFrame:
    """Apply the gold schema to gold tables"""
    schema_cols = GOLD_TABLES[table_name]["columns"]
    return df.select([
        F.col(col_name).cast(col_type).alias(col_name)
        for col_name, col_type in schema_cols
    ])

def build_dim_customer(df: DataFrame) -> DataFrame:
    # Rename and cast data types to match the gold schema
    df_dim = (df
              .withColumn("start_date", F.current_date())
              .withColumn("end_date", F.lit("9999-12-31"))
              .withColumn("is_current", F.lit(True))    
        )
    
    df_dim = df_dim.withColumn(
        "customer_sk",
        F.xxhash64(F.col("customer_key"), F.col("start_date"))
    )

    return apply_gold_schema(df_dim, "dim_customer")


def build_dim_supplier(df: DataFrame) -> DataFrame:
    supp_dim = (df
                .withColumn("start_date", F.current_date())
                .withColumn("end_date", F.lit("9999-12-31"))
                .withColumn("is_current", F.lit(True))    
        )
    
    supp_dim = supp_dim.withColumn(
        "supplier_sk",
        F.xxhash64(F.col("supplier_key"), F.col("start_date"))
    )
    
    return apply_gold_schema(supp_dim, "dim_supplier")

def build_dim_product(df: DataFrame) -> DataFrame:
    
    prod_dim =(df
               .withColumn("start_date", F.current_date())
               .withColumn("end_date", F.lit("9999-12-31"))
               .withColumn("is_current", F.lit(True))
               .withColumnRenamed("part_key", "product_key")
               .withColumnRenamed("part_comment", "product_comment")       
        )

    prod_dim = prod_dim.withColumn(
        "product_sk",
        F.xxhash64(F.col("product_key")))
    
    return apply_gold_schema(prod_dim, "dim_product")

def build_dim_date( spark: SparkSession,
                    start_date: str = "1990-01-01", 
                    end_date: str = "2050-12-31",
                    ) -> DataFrame:
    """Builds a date dimension table with the given start and end dates"""

    df_date_dim = (
        spark
        .range(1)
        .select(
            F.explode(
                F.sequence(
                        F.to_date(F.lit(start_date)),
                        F.to_date(F.lit(end_date)),
                        F.expr("INTERVAL 1 DAY")
                        )
                    )
                .alias("full_date")
           )
        .withColumn("day_of_week", F.dayofweek(F.col("full_date")))
        .select(
            F.date_format(F.col("full_date"), "yyyyMMdd").cast("int").alias("date_key"),
            F.col("full_date"),
            F.year(F.col("full_date")).alias("year"),
            F.quarter(F.col("full_date")).alias("quarter"),
            F.month(F.col("full_date")).alias("month"),
            F.monthname(F.col("full_date")).alias("month_name"),
            F.dayofmonth(F.col("full_date")).alias("day_of_month"),
            F.col("day_of_week"),
            F.dayname(F.col("full_date")).alias("day_name"),
            F.col("day_of_week").isin([1, 7]).alias("is_weekend")
        ))
    
    return apply_gold_schema(df_date_dim, "dim_date")

def build_fact_sales(df):
    pass

def build_fact_orders(df):
    pass

def build_fact_inventory(df):
    pass
