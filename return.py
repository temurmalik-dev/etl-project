from config import get_data, ENDPOINTS, engine
import pandas as pd

# Extract
df_return = get_data(ENDPOINTS['return'], 'return')

#Transform
df_return = df_return[['deal_id', 'subfilial_code', 'deal_time', 'order_deal_id',
                       'delivery_date', 'booked_date', 'room_id', 'room_code', 
                       'sales_manager_name', 'person_code', 'person_id', 'person_name',
                       'person_tin', 'currency_code', 'owner_person_code', 'batch_number',
                       'total_amount', 'status', 'return_products']]

df_return = df_return.astype({
    "deal_id": "int",
    "deal_time": "datetime64[us]",
    "order_deal_id": "int",
    "delivery_date": "datetime64[us]",
    "booked_date": "datetime64[us]",
    "room_id": "int",
    "room_code": "int",
    "person_id": "int",
    "currency_code": "int",
    "total_amount": "float",
    "status": "category"
})

rows = []
for _, row in df_return.iterrows():
    for p in row['return_products']:
        print(p)
        rows.append({'deal_id': row['deal_id'], **p})

return_product = pd.json_normalize(rows)
return_product = return_product.drop(columns=(['external_id', 'serial_number']))
return_product = return_product.astype({
    "product_unit_id": "int",
    "expiry_date": "datetime64[us]",
    "return_quant": "int",
    "product_price": "float",
    "margin_amount": "float",
    "margin_value": "float",
    "vat_percent": "int",
    "vat_amount": "float",
    "sold_amount": "float"
})


df_return = df_return.drop(columns=['return_products'])

return_product.dtypes

df_return
return_product

df_return.to_sql("returns", engine, if_exists="replace", index=True)
return_product.to_sql("return_product", engine, if_exists="replace", index=True)