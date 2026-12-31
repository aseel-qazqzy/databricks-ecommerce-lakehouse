from typing import List, Dict, Tuple
import yaml
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

def load_dq_rules(yaml_path: str, layer: str, table_name: str) -> Dict[str, str]:
    """Loads SQL validation rules for each layer and table from YAML"""
    with open(yaml_path, "r") as f:
        config = yaml.safe_load(f)
    return config.get(layer, {}).get(table_name, {})
    
def profile_dateframe(spark: SparkSession, df: DataFrame, table_name: str, key_cols: List[str] ) -> DataFrame:
    """Generates a data quality profile report (null counts, distinct counts, & duplicate keys)."""
    
    total_rows = df.count()
    distinct_keys = df.select(*key_cols).distinct().count()
    duplicate_rows = total_rows - distinct_keys

    profile_rows = []

    for col_name, dtype in df.dtypes:
        null_count = df.filter(F.col(col_name).isNull()).count()
        null_pct = round((null_count / total_rows) * 100, 2) if total_rows > 0 else 0.0

        profile_rows.append((
            table_name,
            col_name,
            dtype,
            total_rows,
            null_count,
            null_pct,
            duplicate_rows if col_name in key_cols else 0
        ))

        schema = ["table_name", "column_name", "data_type", "total_rows", "null_count", "null_pct", "duplicate_keys"]
        profile_df = spark.createDataFrame(profile_rows, schema=schema)

    return profile_df


def validate_rules(df: DataFrame, rules: Dict[str, F.Column]) -> tuple[DataFrame, DataFrame]:
    """
     Evaluates multiple named validation rules on a DataFrame.
     Returns (valid_df, quarantine_df) with an array of failed rule names on bad rows.
    """

    failure_reasons = [
        F.when(~cond | cond.isNull(), F.lit(rule_name))
        for rule_name, cond in rules.items()
    ]

    # For every row, evaluate these expressions and create a column containing the failed rule names.
    annotated_df = df.withColumn(
        "_failed_rules",
        F.array_compact(F.array(*failure_reasons))
    )

    valid_df = annotated_df.filter(F.size("_failed_rules") == 0).drop("_failed_rules")
    quarantine_df = (
        annotated_df.filter(F.size("_failed_rules") > 0)
        .withColumn("_quarantined_at", F.current_timestamp())
    )


    return valid_df, quarantine_df

def validate_business_rules(df: DataFrame, rules: Dict[str, str]) -> Tuple[DataFrame, DataFrame]:
    """Evaluates SQL rule expressions and returns (valid_df, quarantine_df)."""
    if not rules:
        return df, df.limit(0)

    failure_reasons = [
        F.when(~F.expr(sql_expr) | F.expr(sql_expr).isNull(), F.lit(rule_name))
        for rule_name, sql_expr in rules.items()
    ]

    annotated_df = df.withColumn("_failed_rules", F.array_compact(F.array(*failure_reasons)))

    valid_df = annotated_df.filter(F.size("_failed_rules") == 0).drop("_failed_rules")
    quarantine_df = (
        annotated_df.filter(F.size("_failed_rules") > 0)
        .withColumn("_quarantined_at", F.current_timestamp())
    )
    return valid_df, quarantine_df

# DBTITLE 1,Orders Rules


