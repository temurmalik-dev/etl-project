from config import get_data, ENDPOINTS, engine
import pandas as pd

# Extract
df_legal = get_data(ENDPOINTS['legal_person'], 'legal_person')
df_natural = get_data(ENDPOINTS['natural_person'], 'natural_person')

#Transform
df_legal = df_legal[['person_id', 'name', 'short_name', 'code', 'tin', 'address',
                     'allow_owner', 'is_budgetarian', 'is_client', 'is_supplier', 'state',
                     'groups', 'rooms']]

df_legal = df_legal.astype({
    "person_id": "int",
    "allow_owner": "bool",
    "is_budgetarian": "bool",
    "is_client": "bool",
    "is_supplier": "bool",
    "state": "category"
})

group_rows = []
for _, row in df_legal[['person_id', 'groups']].iterrows():
    for g in row['groups']:
        group_rows.append({
            'person_id':  row['person_id'],
            'group_id':   g['group_id'],
            'group_code': g['group_code'],
            'type_id':    g['type_id'],
            'type_code':  g['type_code'],
        })
legal_person_group = pd.json_normalize(group_rows)
legal_person_group = legal_person_group.drop(columns='type_code')

room_rows = []
for _, row in df_legal[['person_id', 'rooms']].iterrows():
    for r in row['rooms']:
        room_rows.append({
            'person_id': row['person_id'],
            'room_id':   r['room_id'],
            'room_code': r['room_code']
        })
legal_person_room = pd.json_normalize(room_rows)

df_legal_person = df_legal.drop(columns=['groups', 'rooms'])

legal_person_group = legal_person_group.astype({
    "group_id": "int",
    "type_id": "int"
})

legal_person_room = legal_person_room.astype({'room_id': 'int'})

df_natural = df_natural[['person_id', 'first_name', 'gender', 'code', 'is_budgetarian',
                         'is_client', 'is_supplier', 'rooms', 'state']]

df_natural = df_natural.astype({
    "person_id": "int",
    "is_budgetarian": "bool",
    "is_client": "bool",
    "is_supplier": "bool",
    "state": "category"
})

natural_room_rows = []
for _, row in df_legal[['person_id', 'rooms']].iterrows():
    for r in row['rooms']:
        natural_room_rows.append({
            'person_id': row['person_id'],
            'room_id':   r['room_id'],
            'room_code': r['room_code']
        })
natural_person_room = pd.json_normalize(natural_room_rows)
natural_person_room = natural_person_room.astype({'room_id': 'int', 'room_code': 'int'})

df_natural = df_natural.drop(columns='rooms')


df_legal = df_legal.drop(columns=['groups', 'rooms'])
df_natural
natural_person_room
legal_person_room
legal_person_group

df_legal.to_sql("legal_customer", engine, if_exists='replace', index=False)
df_natural.to_sql("natural_customer", engine, if_exists='replace', index=False)
natural_person_room.to_sql("natural_customer_room", engine, if_exists='replace', index=False)
legal_person_group.to_sql("legal_customer_group", engine, if_exists='replace', index=False)
legal_person_room.to_sql("legal_customer_room", engine, if_exists='replace', index=False)
