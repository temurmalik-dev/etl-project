from config import get_data, ENDPOINTS, engine
import pandas as pd

# Extract
df_bank = get_data(ENDPOINTS['bank_operation'], 'bank_operation')

#Transform
df_bank = df_bank[['operation_id', 'operation_date', 
                   'operation_number', 'subfilial_code', 'posted', 'bank_account_code',
                   'cashflow_kind', 'corr_coa_code', 'ref_codes', 'corr_person_code',
                   'currency_code', 'amount']]

df_bank = df_bank.astype({
    "operation_id": "int",
    "operation_date": "datetime64[us]",
    "operation_number": "int",
    "bank_account_code": "str",
    "corr_coa_code": "int",
    "currency_code": "int",
    "amount": "float"
})

rows = []
for _, row in df_bank.iterrows():
    for r in row['ref_codes']:
        rows.append({'operation_id': row['operation_id'], **r})

bank_ref_code = pd.json_normalize(rows) 

bank_ref_code = bank_ref_code.astype({
    "ref_type": "int",
    "ref_id": "int"
})

df_bank = df_bank.drop(columns=['ref_codes'])

df_bank
bank_ref_code

df_bank.to_sql("bank_operations", engine, if_exists="replace", index=False)
bank_ref_code.to_sql("bank_ref_code", engine, if_exists="replace", index=False)