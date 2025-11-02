# MySQL Optimization Project

A realistic e‑commerce dataset plus Python + MySQL scripts to **demonstrate optimization**:
- Indexing impact
- Correlated subquery vs JOIN
- Insert strategies (autocommit vs single transaction vs bulk)

## Quick start
1) Install: `pip install -r requirements.txt`
2) Generate CSVs (large realistic data): `python generate_data.py`
3) Create a MySQL DB (e.g., `test_db`) and update creds in `load_data.py` & `benchmark.py`
4) Load: `python load_data.py`
5) Run benchmarks: `python benchmark.py`

### Sample dataset included
This ZIP also includes a **smaller sample dataset** (in this folder already) you can load right away:
- customers.csv (200)
- products.csv (100)
- orders.csv (5000)
- order_items.csv (~15000)

To scale up, run `generate_data.py` which defaults to 1k customers, 500 products, 50k orders.

## Notes
- Schema intentionally omits certain indexes for baseline comparisons.
- Use `EXPLAIN` to inspect plans before/after creating indexes.
