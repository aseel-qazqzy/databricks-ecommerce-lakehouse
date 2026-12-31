# config/project_config.py

PROJECT_CONFIG = {
    "project_name": "eshop",
    "catalog_prefix": "eshop",
    "schemas": ["bronze", "silver", "gold", "quarantine"],
    "volumes": ["raw_landing"],
    "source_tables": ["orders", "lineitem", "customer", "part", "partsupp", "supplier", "nation", "region"]
}

def get_env_config(env: str ="dev") -> dict:
    """Returns adaptive catalog and schema paths for target environment."""
    catalog = f"{PROJECT_CONFIG['catalog_prefix']}_{env}"
    return {
        "catalog": catalog,
        "bronze" : f"{catalog}.bronze",
        "silver" : f"{catalog}.silver",
        "gold" : f"{catalog}.gold",
        "quarantine": f"{catalog}.quarantine",
        "landing_volume" : f"/Volumes/{catalog}/bronze/raw_landing"
    }

# display(spark.sql("SHOW TABLES FROM samples.tpch"))