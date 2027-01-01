# Reference:
# Typical data cleaning operations:
# - Deduplication
# - Type conversion
# - Null handling
# - Standardization
# - Joins
# - Business validation
from typing import List, Dict, Optional, Tuple
from pyspark.sql import DataFrame
from pyspark.sql.window import Window
from pyspark.sql import functions as F

def deduplicate(df: DataFrame, key_columns:List, order_by=None) -> DataFrame:
    """Remove duplicate rows, keeping the most recent record based on order_by."""
    if not order_by:
        return df.dropDuplicates(key_columns)
   
    window = Window.partitionBy(*key_columns).orderBy(F.col(*order_by).desc_nulls_last())

    df = (
        df.withColumn("row_num", F.row_number().over(window))
        .filter(F.col("row_num") == 1)
        .drop("row_num")
    )

    return df


def convert_types(df: DataFrame, column_types) -> None:
    """Cast columns to the specified types given a {column: type} mapping."""
    pass


def handle_nulls(df: DataFrame, null_strategy: Optional[Dict]=None) -> DataFrame:
    """
    Fill, drop, or flag null values according to the given strategy.
    Example_strategy:
     {
       "fill": {comment": "No comment", "discount":0.0},
       "flag": ["ship_date]    
     }
    """
    if not null_strategy:
        return df
    
    if "fill" in null_strategy and null_strategy["fill"]:
        # null_strategy["fill"] is DICT
        df = df.fillna(null_strategy["fill"]) 

    if "flag" in null_strategy and null_strategy["flag"]:
        columns = df.columns
        for col_name in null_strategy["flag"]:
            if col_name in columns :
                df = df.withColumn(f"is_{col_name}_null", F.col(col_name).isNull())

    return df

    
def standardize_values(df: DataFrame, column_mappings) -> None:
    """Normalize values (e.g. casing, trimming, units) using the given column mappings."""
    pass

def strip_prefix(df: DataFrame, prefix: str) -> DataFrame:
    """Remove the given prefix from the beginning of each value in the specified columns."""
    if not prefix:
        raise ValueError("Prefix cannot be empty.")
    
    columns = df.columns
    for col_name in columns:
        if col_name.startswith(prefix):
            df = df.withColumnRenamed(col_name, col_name[len(prefix):])
    
    return df

def join_datasets(left_df: DataFrame, right_df: DataFrame, on: List[str], how: str="inner") -> DataFrame:
    return left_df.join(right_df, on=on, how=how)



