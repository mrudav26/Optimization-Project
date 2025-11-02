import mysql.connector, csv

DB_HOST="localhost"
DB_USER="root"
DB_PASS="password"
DB_NAME="test_db"

conn = mysql.connector.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME)
cur = conn.cursor()

# Create tables
with open("schema.sql") as f:
    sql = f.read()
for stmt in [s.strip() for s in sql.split(";") if s.strip()]:
    cur.execute(stmt)
conn.commit()
print("Tables created.")

def load_csv(table, path, cols):
    with open(path) as f:
        r = csv.reader(f); next(r)
        placeholders = ",".join(["%s"]*len(cols))
        colnames = ",".join(cols)
        q = f"INSERT INTO {table} ({colnames}) VALUES ({placeholders})"
        batch = []; B=1000
        for row in r:
            batch.append(tuple(row))
            if len(batch)>=B:
                cur.executemany(q, batch); conn.commit(); batch.clear()
        if batch: cur.executemany(q, batch); conn.commit()
    print(f"Loaded {table} from {path}")

load_csv("customers","customers.csv",("id","name","email","city"))
load_csv("products","products.csv",("id","name","category","price"))
load_csv("orders","orders.csv",("id","customer_id","order_date","total_amount"))
load_csv("order_items","order_items.csv",("id","order_id","product_id","quantity","line_total"))

cur.close(); conn.close()
print("Load complete.")
