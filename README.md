# ETL Project

Smartup API'dan ma'lumotlarni olib, pandas bilan tozalab, PostgreSQL bazasiga yuklaydigan ETL jarayoni.

## Jarayon

1. **Extract**: Smartup API'dan ma'lumot olish (`requests`)
2. **Transform**: nested ustunlarni alohida jadvallarga ajratish, turlarni to'g'rilash (`pandas`)
3. **Load**: PostgreSQL'ga yozish (`SQLAlchemy`, `psycopg2`)

## Ma'lumot manbalari

order, return, bank_operation, cash_operation, product, product_group, legal_person, natural_person, inventory

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `config.py` | API manzillari, autentifikatsiya, baza ulanishi |
| `order.py` | Buyurtmalar ETL |
| `return.py` | Qaytarishlar ETL |
| `bank.py` | Bank operatsiyalari ETL |
| `cash.py` | Kassa operatsiyalari ETL |
| `product.py`, `product_group.py` | Mahsulotlar va guruhlar |
| `legal-natural.py` | Yuridik va jismoniy shaxslar |

## Ishga tushirish

1. Kutubxonalarni o'rnating: `pip install -r requirements.txt`
2. `auth.example.json` ni `auth.json` ga nusxalab, o'z ma'lumotlaringizni kiriting
3. Kerakli faylni ishga tushiring, masalan `order.py`

## Texnologiyalar

Python, pandas, requests, SQLAlchemy, PostgreSQL
