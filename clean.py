# REFLECTION 1:
# The most ambiguous decision was how to handle missing customer IDs
# and regions. I would want customer information in order to decide what 
# infomation.needs to be included.


# REFLECTION 2:
# I would say every comment shows my reasoning.


# REFLECTION 3:
# I didn not expect the The maximum revenue to be
# much higher than the median revenue 
#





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


# EXERCISE 3: HANDLE MISSING VALUES

print("\nEXERCISE 3: HANDLE MISSING VALUES")

print("Shape before cleaning:", df.shape)

# Drop rows missing essential information.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing numeric values with their column mean.
# The mean provides an estimate for missing quantities.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

print("Shape after cleaning:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

# EXERCISE 4: FIX DATA TYPES

print("\nEXERCISE 4: FIX DATA TYPES")


df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Invalid or missing dates:", df["order_date"].isna().sum())


df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("-$", "-", regex=False)
)


df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)


df["unit_price"] = df["unit_price"].fillna(
    df["unit_price"].mean()
)


df["quantity_sold"] = df["quantity_sold"].round().astype(int)


df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUpdated data types:")
print(df.dtypes)

print("\nFirst five rows:")
print(df.head())

# EXERCISE 5: REMOVE DUPLICATES

print("\nEXERCISE 5: REMOVE DUPLICATES")


print("Number of duplicate rows:", df.duplicated().sum())


df = df.drop_duplicates()


print("Shape after removing duplicates:", df.shape)


# EXERCISE 6: ANALYZE SUSPICIOUS STATISTICS

print("\nEXERCISE 6: ANALYZE SUSPICIOUS STATISTICS")


print(df.describe())


print("\nRows with quantity 9999:", (df["quantity_sold"] == 9999).sum())

df = df[df["quantity_sold"] != 9999]


print("Shape after removing placeholder quantities:", df.shape)


print("\nNegative revenue records:", (df["revenue"] < 0).sum())


# SUSPICIOUS STATISTICS:
#
# 1. Extremely high quantity_sold values may indicate data-entry
#    errors or placeholder instead of actual purchases.
#
# 2. Negative revenue values could represent refunds or returns 
#
# 3. A quantity_sold value of 9999 is treated as a placeholder
#    and not an actual sale, so those rows are removed.


# EXERCISE 7: SAVE THE CLEANED CSV

print("\nEXERCISE 7: SAVE THE CLEANED CSV")

# Save the cleaned DataFrame to a new CSV file.
df.to_csv("data/clean_sales.csv", index=False)

print("Cleaned CSV file saved successfully.")

# Reload the CSV without specifying date formats.
df_check = pd.read_csv("data/clean_sales.csv")

print("\nInformation after reloading without parse_dates:")
df_check.info()

# Reload the CSV while converting order_date into datetime.
df_check_dates = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nInformation after reloading with parse_dates:")
df_check_dates.info()

print("\nFirst five rows of cleaned data:")
print(df_check_dates.head())


