# compare_search.py
import time
from product import Product
from hash_table import HashTable

# Prepare data
hash_table = HashTable(10)
array = []

products = [Product(i, f"Product{i}", i*2.5, i*10) for i in range(1, 1001)]

# Insert data
for p in products:
    hash_table.insert(p.product_id, p)
    array.append(p)

# Measure hash table search
start = time.time_ns()
for p in products:
    hash_table.search(p.product_id)
end = time.time_ns()
print("HashTable Search Time (ns):", end - start)

# Measure array search
start = time.time_ns()
for p in products:
    for item in array:
        if item.product_id == p.product_id:
            break
end = time.time_ns()
print("Array Search Time (ns):", end - start)
