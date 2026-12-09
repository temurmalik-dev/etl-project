from config import get_data, ENDPOINTS, engine
import pandas as pd

# Extract
df_cash = get_data(ENDPOINTS['cash_operation'], 'cash_operation')


#Transform
df_cash = df_cash[['operation_id', 'operation_date', 'operation_number', 'posted',
                   'cashflow_kind', 'corr_coa_code', 'currency_code', 'amount', 'note']]

df_cash = df_cash.astype({
    "operation_id": "int",
    "operation_date": "datetime64[us]",
    "operation_number": "int",
    "corr_coa_code": "int",
    "currency_code": "int",
    "amount": "float"
})

df_cash.to_sql("cash_operations", engine, if_exists="replace", index=False)