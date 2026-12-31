GOLD_TABLES = {

    "dim_customer": {
        "primary_key": ["customer_key"],
        "columns": [
   
        ],
    },
    "dim_supplier": {
        "primary_key": ["supplier_key"],
        "columns": [
          
        ],
    },
    "dim_product": {
        "primary_key": ["product_sk"],
        "columns": [

        ],
    },
    "part_suppliers": {
        "primary_key": ["part_key", "supplier_key"],
        "columns": [
 
        ],
    },
     "dim_date": {
        "primary_key": ["date_key"],
        "columns": [

        ],
    },
    
    "fact_sales": {
        "primary_key": ["order_key", "line_number"],
        "columns": [
     
        ],
    },
    "fact_inventory": {
        "primary_key": ["product_sk", "supplier_key"],
        "columns": [
       
        ],
    },
}
