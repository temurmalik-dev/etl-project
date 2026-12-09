from config import get_data, ENDPOINTS,engine
import pandas as pd

# Extract
df_product = get_data(ENDPOINTS['inventory'], 'inventory')

#Transform
df_product = df_product[['product_id', 'code', 'name', 'short_name', 
                         'box_quant', 'state', 'order_no', 'article_code', 
                         'groups', 'inventory_kinds', 'sector_codes']]


df_product = df_product.astype({
    "product_id": "int",
    "box_quant": "Int64",
    "order_no": "Int64"
})

df_product

rows = []
for _, row in df_product[['product_id', 'groups']].iterrows():
    for g in row['groups']:
        rows.append({
          'product_id': row['product_id'],
          'group_id': g['group_id'],
          'group_code': g['group_code'],
          'type_id': g['type_id'],
          'type_code': g['type_code']
        })
prod_group = pd.json_normalize(rows)
prod_group = prod_group.drop(columns=["type_code"])


inv = df_product[["product_id", "inventory_kinds"]].explode("inventory_kinds")
inv = pd.concat(
    [inv["product_id"].reset_index(drop=True),
     pd.json_normalize(inv["inventory_kinds"]).reset_index(drop=True)],
    axis=1,
)

sec = df_product[["product_id", "sector_codes"]].explode("sector_codes")
sec = pd.concat(
    [sec["product_id"].reset_index(drop=True),
     pd.json_normalize(sec["sector_codes"]).reset_index(drop=True)],
    axis=1,
)

df_product = df_product.drop(columns=["groups", "inventory_kinds", "sector_codes"])


df_product
prod_group
inv
sec

df_product.to_sql("products", engine, if_exists='replace', index=False)
prod_group.to_sql("nested_prod_group", engine, if_exists='replace', index=False)
inv.to_sql("inventory_kind", engine, if_exists='replace', index=False)
