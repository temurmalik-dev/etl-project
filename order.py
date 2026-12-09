import requests
import pandas as pd
from config import data, get_header, ENDPOINTS, engine

def get_data_by_dates(url, key, start, end):
    session = requests.Session()
    all_rows = []

    for d in pd.date_range(start, end, freq="MS"):      # har oyning 1-kuni
        d_end = d + pd.offsets.MonthEnd(0)               # shu oyning oxirgi kuni
        resp = session.get(
            url,
            auth=(data['username'], data['password']),
            headers=get_header(),
            params={
                "begin_deal_date": d.strftime("%d.%m.%Y"),
                "end_deal_date":   d_end.strftime("%d.%m.%Y"),
            },
            timeout=120,
        )
        resp.raise_for_status()
        batch = resp.json().get(key, [])
        print(d.strftime("%Y-%m"), len(batch))
        all_rows.extend(batch)

    return pd.json_normalize(all_rows)

# Extract
df_order = get_data_by_dates(ENDPOINTS["order"], "order", "2023-01-01", "2026-12-07")

#Transform
df_order = df_order.drop(columns=['filial_code', 'external_id',
'invoice_external_id', 'subfilial_code', 'delivery_number', 'robot_code', 'lap_code',
'sales_manager_code', 'expeditor_id', 'expeditor_code', 'expeditor_name', 'driver_id',
'driver_code', 'driver_name', 'person_local_code', 'person_latitude', 'person_longitude',
'manager_code', 'van_code', 'contract_code', 'contract_number', 'invoice_number', 
'visit_payment_type_code', 'note', 'deal_note', 'delivery_address_full', 'visit_id', 'total_weight_netto',
'total_weight_brutto', 'total_litre', 'order_gifts', 'order_actions', 'order_consignments',
'return_reason_code'
])

df_order = df_order.drop(columns=['marking_attaching_method'])


df_order = df_order.astype({
    "filial_id": "Int64",
    "deal_id": "Int64",
    "room_id": "Int64",
    "room_code": "Int64",
    "sales_manager_id": "Int64",
    "person_id": "Int64",
    "currency_code": "Int64",
    "modified_id": "Int64",
    "total_amount": "float",
    "deal_margin_value": "float",
    "room_name": "string",
    "sales_manager_name": "string",
    "person_code": "string",
    "person_name": "string",
    "person_tin": "string",
    "owner_person_code": "string",
    "payment_type_code": "string",
    "delivery_address_short": "string",
    "status": "category",
    "deal_margin_kind": "category",
})


df_order["deal_time"]     = pd.to_datetime(df_order["deal_time"], format="%d.%m.%Y %H:%M:%S")
df_order["delivery_date"] = pd.to_datetime(df_order["delivery_date"], format="%d.%m.%Y")
df_order["booked_date"]   = pd.to_datetime(df_order["booked_date"], format="%d.%m.%Y")


for c in ["with_marking", "self_shipment"]:
    df_order[c] = df_order[c].map({"Y": True, "N": False}).astype("boolean")

df_order

rows = []
for _, row in df_order.iterrows():
    for p in row["order_products"]:
        rows.append({"deal_id": row["deal_id"], **p})

order_product = pd.json_normalize(rows)
order_product = order_product.drop(columns=['external_id', 'product_local_code', 'serial_number',
                                           'action_margins' ])

order_product["product_barcode"] = (
    order_product["product_barcode"]
    .astype("string")
    .str.replace(r"\(.*?\)", "", regex=True)
    .str.strip()
)

order_product = order_product.astype({
    "product_unit_id": "Int64",
    "product_id": "Int64",
    "product_barcode": "Int64",
    "order_quant": "Int64",
    "return_quant": "Int64",
    "product_price": "float",
    "margin_amount": "Int64",
    "margin_value": "Int64",
    "vat_amount": "float",
    "vat_percent": "Int64",
    "price_type_id": "Int64",
    "expiry_date": "datetime64[us]",
    "sold_quant": "Int64",
    "sold_amount": "float"
})




rows = []
for _, row in order_product.iterrows():
    for d in row["details"]:
        rows.append({
            "deal_id": row["deal_id"],
            "product_unit_id": row["product_unit_id"],
            **d,
        })

order_product_detail = pd.json_normalize(rows)
order_product_detail = order_product_detail.astype({
    "product_unit_id": "int",
    "expiry_date": "datetime64[us]",
    "sold_quant": "Int64"
})

df_order = df_order.drop(columns=['order_products'])
order_product = order_product.drop(columns=['details'])

df_order 
order_product
order_product_detail

df_order.to_sql("orders", engine, if_exists="replace", index=False)
order_product.to_sql("order_product", engine, if_exists="replace", index=False)
order_product_detail.to_sql("order_product_detail", engine, if_exists="replace", index=False)