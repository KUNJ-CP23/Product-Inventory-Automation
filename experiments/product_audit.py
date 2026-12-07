from data_processing import read_excel_file

product_df = read_excel_file("input/Product Details XL.xls")

# Keywords to investigate
search_terms = [
    "cauliflower",
    "lettuce",
    "mint",
    "beetroot",
    "yellow capsicum",
    "palak",
    "raw banana",
    "papaya",
    "rose apple"
]

for term in search_terms:

    mask = (
        product_df["parent_product_name"]
        .fillna("")
        .str.contains(term, case=False, regex=False)
    )

    results = product_df[mask]

    print("\n" + "=" * 80)
    print("SEARCH:", term)
    print("MATCHING RECORDS:", len(results))
    print("=" * 80)

    if results.empty:
        print("No matching product found.")
        continue

    columns = [
        "product_id",
        "parent_product_name",
        "child_product_name",
        "price",
        "mrp_price",
        "stock",
        "quantity",
        "unit",
        "Category",
        "Sub-category"
    ]

    print(results[columns].to_string(index=False))