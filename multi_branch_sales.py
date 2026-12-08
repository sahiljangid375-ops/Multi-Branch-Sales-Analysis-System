# ============================================================
#  PROJECT : Multi-Branch Sales Analysis System
#  NAME    : SAHIL JANGID
#  CONCEPTS: 2D / 3D / 4D Array  +  Address Calculation
# ============================================================

# ---------- 1. TAKING DETAILS FROM USER ----------

print("=" * 55)
print("   MULTI-BRANCH SALES ANALYSIS SYSTEM")
print("=" * 55)

num_branches = int(input("How many branches do you have? "))
num_products = int(input("How many products do you sell? "))
num_months   = int(input("For how many months? (e.g. 3) "))

branches = []
for i in range(num_branches):
    name = input(f"Enter name of Branch {i+1}: ")
    branches.append(name)

products = []
for j in range(num_products):
    name = input(f"Enter name of Product {j+1}: ")
    products.append(name)

# ---------- 2. FILLING THE 3D ARRAY (Branch x Product x Month) ----------

sales = []   # 3D array : sales[branch][product][month]
for i in range(num_branches):
    branch_data = []
    print(f"\n--- Enter sales for {branches[i]} ---")
    for j in range(num_products):
        product_data = []
        for k in range(num_months):
            val = int(input(f"  {products[j]} | Month {k+1} sales: "))
            product_data.append(val)
        branch_data.append(product_data)
    sales.append(branch_data)

# ---------- 3. SHOWING THE 3D ARRAY (4D = adding YEAR dimension) ----------

print("\n" + "=" * 55)
print(" SALES DATA (3D: Branch -> Product -> Month)")
print("=" * 55)
print("NOTE: Each sheet below = one YEAR. Multiple years together")
print("      make it a 4D array [Year][Branch][Product][Month].")
print("=" * 55)

for i in range(num_branches):
    print(f"\nBRANCH: {branches[i]}")
    header = f"{'Product':<15}"
    for k in range(num_months):
        header += f"{'M'+str(k+1):>6}"
    header += f"{'Total':>8}"
    print(header)
    for j in range(num_products):
        row = sales[i][j]
        line = f"{products[j]:<15}"
        for k in range(num_months):
            line += f"{row[k]:>6}"
        line += f"{sum(row):>8}"
        print(line)

# ---------- 4. ANALYSIS ----------

print("\n" + "=" * 55)
print(" FINAL ANALYSIS REPORT")
print("=" * 55)

branch_totals = []
for i in range(num_branches):
    total = sum(sum(row) for row in sales[i])
    branch_totals.append(total)
    print(f"Total sales of {branches[i]:<15} = {total}")

product_totals = [0] * num_products
for j in range(num_products):
    for i in range(num_branches):
        product_totals[j] += sum(sales[i][j])

print()
for j in range(num_products):
    print(f"Total sales of {products[j]:<15} = {product_totals[j]}")

best_branch  = branch_totals.index(max(branch_totals))
best_product = product_totals.index(max(product_totals))

print("\n--> BEST BRANCH  :", branches[best_branch],
      "with sales", branch_totals[best_branch])
print("--> BEST PRODUCT :", products[best_product],
      "with sales", product_totals[best_product])

# ---------- 5. ADDRESS CALCULATION (Row Major Order) ----------

print("\n" + "=" * 55)
print(" ADDRESS CALCULATION (Row Major Order, 2D Array)")
print("=" * 55)

base   = int(input("\nEnter Base Address (e.g. 1000): "))
size   = int(input("Enter Size of each element in bytes (e.g. 4): "))
rows   = num_branches
cols   = num_products
row_no = int(input(f"Enter row index (0 to {rows-1}): "))
col_no = int(input(f"Enter column index (0 to {cols-1}): "))

# For a 2D array stored in row-major order:
# Address of A[i][j] = Base + [(i * cols) + j] * size
address = base + ((row_no * cols) + col_no) * size

print(f"\nFormula: Address = Base + [(i x {cols}) + j] x {size}")
print(f"Address of element [{row_no}][{col_no}] = {address}")

print("\nThank you! Project completed.")

