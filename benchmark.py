import mysql.connector, time

DB_HOST="localhost"
DB_USER="root"
DB_PASS="password"
DB_NAME="test_db"

conn = mysql.connector.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, database=DB_NAME)
cur = conn.cursor(buffered=True)

def t(query, params=None, fetch=True):
    s=time.time(); cur.execute(query, params or ())
    if fetch: cur.fetchall()
    return time.time()-s

print("== MySQL Optimization Benchmarks ==")

# 1) Indexing effect
print("\n[1] Indexing: COUNT orders by customer_id")
cur.execute("DROP INDEX IF EXISTS idx_customer_id ON orders"); conn.commit()
baseline = t("SELECT COUNT(*) FROM orders WHERE customer_id=%s",(42,))
print(f"Without index: {baseline:.4f}s")
cur.execute("CREATE INDEX idx_customer_id ON orders(customer_id)"); conn.commit()
with_index = t("SELECT COUNT(*) FROM orders WHERE customer_id=%s",(42,))
print(f"With index   : {with_index:.4f}s  (speedup ~{(baseline/with_index) if with_index>0 else float('inf'):.1f}x)")

# 2) Subquery vs JOIN
print("\n[2] Correlated subquery vs JOIN for orders per customer")
subq = t("""
SELECT c.id,(SELECT COUNT(*) FROM orders o WHERE o.customer_id=c.id) AS cnt
FROM customers c
""")
print(f"Correlated subquery: {subq:.4f}s")
join = t("""
SELECT c.id, COUNT(o.id) AS cnt
FROM customers c LEFT JOIN orders o ON o.customer_id=c.id
GROUP BY c.id
""")
print(f"JOIN + GROUP BY   : {join:.4f}s  (speedup ~{(subq/join) if join>0 else float('inf'):.1f}x)")

# 3) Insert strategies
print("\n[3] Insert strategies (50k rows)")
cur.execute("DROP TABLE IF EXISTS insert_test")
cur.execute("CREATE TABLE insert_test (id INT AUTO_INCREMENT PRIMARY KEY, value INT, note VARCHAR(50))")
conn.commit()

N=50000

# A) autocommit each
cur.execute("TRUNCATE TABLE insert_test"); conn.commit()
start=time.time()
for i in range(N):
    cur.execute("INSERT INTO insert_test (value,note) VALUES (%s,%s)",(i,f"Note{i}"))
    conn.commit()
a=time.time()-start
print(f"Autocommit each   : {a:.2f}s")

# B) one transaction
cur.execute("TRUNCATE TABLE insert_test"); conn.commit()
start=time.time()
for i in range(N):
    cur.execute("INSERT INTO insert_test (value,note) VALUES (%s,%s)",(i,f"Note{i}"))
conn.commit(); b=time.time()-start
print(f"Single transaction: {b:.2f}s  (speedup vs A ~{a/b if b>0 else float('inf'):.1f}x)")

# C) bulk VALUES
cur.execute("TRUNCATE TABLE insert_test"); conn.commit()
vals = ",".join([f"({i},'Note{i}')" for i in range(N)])
start=time.time()
cur.execute("INSERT INTO insert_test (value,note) VALUES "+vals)
conn.commit(); c=time.time()-start
print(f"Bulk insert       : {c:.2f}s  (vs single tx ~{b/c if c>0 else float('inf'):.1f}x, vs A ~{a/c if c>0 else float('inf'):.1f}x)")

cur.close(); conn.close()
print("\nDone.")
