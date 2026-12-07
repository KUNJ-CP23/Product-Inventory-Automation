from data_processing import read_excel_file
from rapidfuzz import process, fuzz

# Read both files
farmer_df = read_excel_file("input/Farmer Extract XL.xls")
product_df = read_excel_file("input/Product Details XL.xls")


# Combine parent and child product names
product_df["search_name"] = (
    product_df["parent_product_name"].fillna("") + " " +
    product_df["child_product_name"].fillna("")
)


# Normalize product names
def normalize_name(name):
    return str(name).lower().strip()


product_df["search_name"] = product_df["search_name"].apply(
    normalize_name
)


# Find possible matches
for _, farmer in farmer_df.iterrows():

    farmer_name = normalize_name(farmer["Product name"])

    matches = process.extract(
        farmer_name,
        product_df["search_name"].tolist(),
        scorer=fuzz.token_set_ratio,
        limit=5
    )

    print("\n" + "=" * 70)
    print(f"FARMER PRODUCT: {farmer['Product name']}")
    print(f"Category: {farmer['Product Category']}")
    print(f"Unit: {farmer['Unit']}")
    print("-" * 70)

    for match_name, score, index in matches:

        candidate = product_df.iloc[index]

        print(
            f"Score: {score:.2f}% | "
            f"Parent: {candidate['parent_product_name']} | "
            f"Child: {candidate['child_product_name']} | "
            f"Unit: {candidate['unit']} | "
            f"Type: {candidate['type']}"
        )