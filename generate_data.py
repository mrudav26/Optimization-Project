"""
Generate realistic CSVs for customers, products, orders, order_items.
Adjust sizes with the constants below.
"""
import csv, random
from datetime import datetime, timedelta

# Tunable sizes
NUM_CUSTOMERS = 1000
NUM_PRODUCTS  = 500
NUM_ORDERS    = 50000
MAX_ITEMS_PER_ORDER = 5

CUSTOMERS_CSV = "customers.csv"
PRODUCTS_CSV  = "products.csv"
ORDERS_CSV    = "orders.csv"
ORDER_ITEMS_CSV = "order_items.csv"

PRODUCT_CATEGORIES = ["Category A","Category B","Category C","Category D"]

def gen_customers():
    with open(CUSTOMERS_CSV,"w",newline="") as f:
        w = csv.writer(f); w.writerow(["id","name","email","city"])
        for i in range(1, NUM_CUSTOMERS+1):
            w.writerow([i, f"Customer{i}", f"customer{i}@example.com", f"City{random.randint(1,100)}"])

def gen_products():
    with open(PRODUCTS_CSV,"w",newline="") as f:
        w = csv.writer(f); w.writerow(["id","name","category","price"])
        for i in range(1, NUM_PRODUCTS+1):
            w.writerow([i, f"Product{i}", random.choice(PRODUCT_CATEGORIES), round(random.uniform(5,500),2)])

def gen_orders_and_items():
    with open(ORDERS_CSV,"w",newline="") as fo, open(ORDER_ITEMS_CSV,"w",newline="") as fi:
        wo = csv.writer(fo); wi = csv.writer(fi)
        wo.writerow(["id","customer_id","order_date","total_amount"])
        wi.writerow(["id","order_id","product_id","quantity","line_total"])
        start = datetime.now() - timedelta(days=365)
        item_id = 1
        for oid in range(1, NUM_ORDERS+1):
            cust_id = random.randint(1, NUM_CUSTOMERS)
            d = start + timedelta(days=random.randint(0,364))
            n_items = random.randint(1, MAX_ITEMS_PER_ORDER)
            total = 0.0
            for _ in range(n_items):
                prod = random.randint(1, NUM_PRODUCTS)
                qty = random.randint(1,5)
                price = round(random.uniform(5,500),2)
                line = round(price*qty,2)
                wi.writerow([item_id, oid, prod, qty, line])
                item_id += 1
                total += line
            wo.writerow([oid, cust_id, d.strftime("%Y-%m-%d"), round(total,2)])

if __name__ == "__main__":
    gen_customers()
    gen_products()
    gen_orders_and_items()
    print("CSV files generated.")
