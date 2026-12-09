from config import get_data, ENDPOINTS, engine
import pandas as pd

# Extract
df_product_group = get_data(ENDPOINTS['product_group'], 'product_group')

df_product_group = df_product_group.astype({
    "product_group_id": "int",
    "product_kind": "bool",
    "state": "category"
})

rows = []
for _, row in df_product_group.iterrows():
    for t in row['product_group_types']:
        rows.append({
            'product_group_id': row['product_group_id'], 
            'product_type_id':  t.get('product_type_id'),
            'code':             t.get('code')
        })
product_group_type = pd.json_normalize(rows)

df_product_group = df_product_group.drop(columns=['product_group_types'])

product_group_type = product_group_type.drop(columns='code')

df_product_group
product_group_type

df_product_group.to_sql("product_group", engine, if_exists='replace', index=False)
product_group_type.to_sql("product_group_type", engine, if_exists='replace', index=False)