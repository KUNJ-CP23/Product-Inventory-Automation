from data_processing import read_excel_file

# Read both Excel files
farmer_df = read_excel_file("input/Farmer Extract XL.xls")
product_df = read_excel_file("input/Product Details XL.xls")


# Function to inspect a dataset
def inspect_data(df, name):

    print(f"\n{'=' * 50}")
    print(f"{name} DATA INSPECTION")
    print(f"{'=' * 50}")

    # Display column names
    print("\n1. COLUMN NAMES")
    print(df.columns.tolist())

    # Display data types
    print("\n2. DATA TYPES")
    print(df.dtypes)

    # Display missing values
    print("\n3. MISSING VALUES")
    print(df.isnull().sum())

    # Display duplicate rows
    print("\n4. DUPLICATE ROWS")
    print(df.duplicated().sum())

    # Display sample records
    print("\n5. SAMPLE DATA")
    print(df.head(10).to_string())


# Inspect both datasets
inspect_data(farmer_df, "FARMER EXTRACT")
inspect_data(product_df, "PRODUCT CATALOGUE")

print("\nPRODUCT CATEGORIES")
print(product_df["Category"].value_counts().to_string())

print("\nPRODUCT SUB-CATEGORIES")
print(product_df["Sub-category"].value_counts().to_string())

print("\nPRODUCT TYPES")
print(product_df["type"].value_counts().to_string())

print("\nPRODUCT UNITS")
print(product_df["unit"].value_counts().to_string())

print("\nFARMER CATEGORIES")
print(farmer_df["Product Category"].value_counts().to_string())

print("\nFARMER UNITS")
print(farmer_df["Unit"].value_counts().to_string())