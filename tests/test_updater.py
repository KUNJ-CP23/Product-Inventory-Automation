import sys
import os

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from data_processing import read_excel_file
from product_matching import match_products
from excel_updater import update_catalogue


# Step 1: Read both Excel files
farmer_df = read_excel_file("input/Farmer Extract XL.xls")
catalogue_df = read_excel_file("input/Product Details XL.xls")


# Step 2: Find confirmed product matches
matches, manual_review, unmatched = match_products(
    farmer_df,
    catalogue_df
)

# Step 3: Update the product catalogue
updated_df, update_log = update_catalogue(
    farmer_df,
    catalogue_df,
    matches
)


# Step 4: Display update details
print("\n========== EXCEL UPDATE REPORT ==========")

for item in update_log:

    print(f"\nProduct: {item['farmer_product']}")
    print(f"Product ID: {item['product_id']}")
    print(f"Old Sale Price: {item['old_sale_price']}")
    print(f"New Sale Price: {item['new_sale_price']}")
    print(f"Old MRP: {item['old_mrp']}")
    print(f"New MRP: {item['new_mrp']}")
    print(f"Old Stock: {item['old_stock']}")
    print(f"Delivered Packs: {item['delivered_packs']}")
    print(f"New Stock: {item['new_stock']}")


# Step 5: Define expected stock values
expected_stock = {
    "5": 1035,
    "0x4r": 8,
    "15": 5,
    "111": 8
}


# Step 6: Validate updated stock
for product_id, expected in expected_stock.items():

    actual = updated_df.loc[
        updated_df["product_id"].astype(str) == product_id,
        "stock"
    ].iloc[0]

    assert actual == expected, (
        f"Stock validation failed for Product ID {product_id}"
    )


# Step 7: Check that unrelated columns remain unchanged
unchanged_columns = [
    column for column in catalogue_df.columns
    if column not in ["price", "mrp_price", "stock"]
]

assert updated_df[unchanged_columns].equals(
    catalogue_df[unchanged_columns]
), "Unrelated catalogue fields were modified."


# Step 8: Display final test summary
print("\n========== TEST SUMMARY ==========")

print("Total Products:", len(farmer_df))
print("Products Updated:", len(update_log))
print("Unmatched Products:", len(unmatched))
print("Stock Calculations: PASSED")
print("Unchanged Columns: PASSED")

print("\nTEST PASSED: Excel updating logic is working correctly!")