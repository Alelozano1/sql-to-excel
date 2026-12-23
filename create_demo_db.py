"""Create demo.db, a small SQLite database with fake data, so the app runs out of the box."""

import random
import sqlite3

random.seed(42)
con = sqlite3.connect("demo.db")
cur = con.cursor()

cur.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS coupons;
CREATE TABLE events    (event_id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, full_name TEXT, email TEXT);
CREATE TABLE coupons   (coupon_id INTEGER PRIMARY KEY, code TEXT);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY, event_id INTEGER, customer_id INTEGER,
    coupon_id INTEGER, status TEXT, category TEXT, shirt_size TEXT
);
""")

events = ["City Marathon", "Night Run 10K", "Trail Challenge"]
first = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Felipe", "Gabi", "Hugo"]
last = ["Silva", "Souza", "Costa", "Lima", "Rocha", "Alves"]

cur.executemany("INSERT INTO events VALUES (?, ?)", list(enumerate(events, 1)))
customers = []
for i in range(1, 51):
    name = f"{random.choice(first)} {random.choice(last)}"
    customers.append((i, name, f"{name.lower().replace(' ', '.')}{i}@example.com"))
cur.executemany("INSERT INTO customers VALUES (?, ?, ?)", customers)
cur.executemany("INSERT INTO coupons VALUES (?, ?)", [(i, f"PROMO{i:03d}") for i in range(1, 11)])

orders = []
for oid in range(1001, 1101):
    orders.append((
        oid,
        random.randint(1, 3),
        random.randint(1, 50),
        random.choice([None, None, random.randint(1, 10)]),
        random.choice(["paid", "paid", "paid", "cancelled"]),
        random.choice(["5K", "10K", "21K"]),
        random.choice(["S", "M", "L", "XL"]),
    ))
cur.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?)", orders)

con.commit()
con.close()
print("demo.db created: 3 events, 50 customers, 100 orders (IDs 1001-1100)")
