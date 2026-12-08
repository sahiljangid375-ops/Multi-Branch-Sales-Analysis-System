# Multi-Branch Sales Analysis System

## Project Overview
This project analyzes sales data of multiple branches of a company.
The user enters branch names, product names, and sales figures month-wise.
The program then displays the full data, calculates totals, finds the
best-performing branch and product, and demonstrates **Address Calculation**
for a 2D array stored in Row Major Order.

## Concepts Used (DSA Topics)
1. **2D Array** – Branch x Product totals table
2. **3D Array** – sales[Branch][Product][Month] main data structure
3. **4D Array** – adding a Year dimension gives [Year][Branch][Product][Month]
   (explained in the program output)
4. **Address Calculation** – Row Major Order formula:
   `Address = Base + [(i x columns) + j] x size`

## How to Run
1. Open the file `multi_branch_sales.py` in any Python editor
   (or an online compiler like programiz).
2. Run the program and enter the details when asked:
   - Number of branches, products, and months
   - Names of branches and products
   - Sales of each product for each month
   - Base address, element size, and index [i][j] for address calculation
3. The final report and calculated address will be displayed.

## Sample Input
```
How many branches do you have? 2
How many products do you sell? 2
For how many months? 3
Enter name of Branch 1: Delhi
Enter name of Branch 2: Jaipur
Enter name of Product 1: Laptop
Enter name of Product 2: Mobile

--- Enter sales for Delhi ---
  Laptop | Month 1 sales: 100
  Laptop | Month 2 sales: 200
  Laptop | Month 3 sales: 150
  Mobile | Month 1 sales: 120
  Mobile | Month 2 sales: 180
  Mobile | Month 3 sales: 90

--- Enter sales for Jaipur ---
  Laptop | Month 1 sales: 80
  Laptop | Month 2 sales: 110
  Laptop | Month 3 sales: 95
  Mobile | Month 1 sales: 105
  Mobile | Month 2 sales: 160
  Mobile | Month 3 sales: 70

Enter Base Address: 1000
Enter Size of each element in bytes: 4
Enter row index (0 to 1): 1
Enter column index (0 to 1): 0
```

## Sample Output
```
BRANCH: Delhi
Product            M1    M2    M3   Total
Laptop            100   200   150     450
Mobile            120   180    90     390

BRANCH: Jaipur
Product            M1    M2    M3   Total
Laptop             80   110    95     285
Mobile            105   160    70     335

=======================================================
 FINAL ANALYSIS REPORT
=======================================================
Total sales of Delhi           = 840
Total sales of Jaipur          = 620

Total sales of Laptop          = 735
Total sales of Mobile          = 725

--> BEST BRANCH  : Delhi with sales 840
--> BEST PRODUCT : Laptop with sales 735

=======================================================
 ADDRESS CALCULATION (Row Major Order, 2D Array)
=======================================================
Formula: Address = Base + [(i x 2) + j] x 4
Address of element [1][0] = 1008

Thank you! Project completed.
```

## Address Calculation Explanation
For a 2D array stored in **Row Major Order**:

```
Address of A[i][j] = Base + [(i x number_of_columns) + j] x size
```

Example: Base = 1000, size = 4 bytes, rows = 2, columns = 2,
element [1][0] -> 1000 + [(1 x 2) + 0] x 4 = **1008**

This formula gives the direct memory location of any element without
searching, i.e., access in constant time O(1).

## Applications
- Comparing performance of different branches
- Finding the best-selling product
- Understanding how multi-dimensional arrays are stored in memory
- Direct memory addressing in row-major order

## Author
**SAHIL JANGID**

## Language
Python 3

