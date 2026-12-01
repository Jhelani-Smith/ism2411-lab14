
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print("EXERCISE 1: DATA INFORMATION")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nMissing value percentages:")
print((df.isnull().sum() / len(df) * 100).round(2))

print("\nColumn data types:")
print(df.dtypes)

# Data quality observations:
# DATA QUALITY ISSUES:
#
# 1. The region column has missing values. For example, order ORD-10044
#    does not list a region. 
#
# 2. The customer_id column has missing values. For example, orders
#    ORD-10054 and ORD-10061 do not have customer IDs. 
#
# 3. The order_date column contains inconsistent date formats.
#
# 4. The quantity_sold column has missing values. 
#
# 5. Some order records appear more than once, such as ORD-10110.
#   


# EXERCISE 2: STANDARDIZE COLUMN NAMES

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nUpdated column names:")
print(df.columns.tolist())
