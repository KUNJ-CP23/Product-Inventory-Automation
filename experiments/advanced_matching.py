from data_processing import read_excel_file
from rapidfuzz import process, fuzz

# Read files
farmer_df = read_excel_file("input/Farmer Extract XL.xls")
product_df = read_excel_file("input/Product Details XL.xls")

# Prepare searchable catalogue names
product_df["search_name"] = (
    product_df["parent_product_name"].fillna("").astype(str)
)

product_df["search_name"] = (
    product_df["search_name"]
    .str.lower()
    .str.strip()
)


# Search each farmer product
for _, farmer in farmer_df.iterrows():

    farmer_name = farmer["Product name"].lower().strip()

    matches = process.extract(
        farmer_name,
        product_df["search_name"].tolist(),
        scorer=fuzz.WRatio,
        limit=10
    )

    print("\n" + "=" * 90)
    print(f"FARMER PRODUCT: {farmer['Product name']}")
    print(f"Farmer Category: {farmer['Product Category']}")
    print(f"Farmer Unit: {farmer['Unit']}")
    print("-" * 90)

    for name, score, index in matches:

        candidate = product_df.iloc[index]

        print(f"\nSimilarity Score: {score:.2f}")

        print("Parent Name:", candidate["parent_product_name"])
        print("Child Name:", candidate["child_product_name"])
        print("Category:", candidate["Category"])
        print("Sub-category:", candidate["Sub-category"])
        print("Unit:", candidate["unit"])
        print("Quantity:", candidate["quantity"])
        print("Stock:", candidate["stock"])
        print("Type:", candidate["type"])