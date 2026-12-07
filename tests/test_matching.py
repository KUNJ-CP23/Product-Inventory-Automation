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


# Step 1: Read both Excel files
farmer_df = read_excel_file("input/Farmer Extract XL.xls")
catalogue_df = read_excel_file("input/Product Details XL.xls")


# Step 2: Perform product matching
matches, manual_review, unmatched = match_products(
    farmer_df,
    catalogue_df
)

# Step 3: Display confirmed matches
print("\n========== CONFIRMED MATCHES ==========")

for item in matches:
    print(
        f"Farmer Product: {item['farmer_product']} | "
        f"Product ID: {item['product_id']} | "
        f"Reason: {item['reason']}"
    )


# Step 4: Display unmatched products
print("\n========== UNMATCHED PRODUCTS ==========")

for item in unmatched:
    print(
        f"Farmer Product: {item['farmer_product']} | "
        f"Reason: {item['reason']}"
    )


# Step 5: Display matching summary
print("\n========== MATCHING SUMMARY ==========")

print("Total Farmer Products:", len(farmer_df))
print("Matched Products:", len(matches))
print("Manual Review Products:", len(manual_review))
print("Unmatched Products:", len(unmatched))


# Step 6: Validate expected results
assert len(matches) == 4, "Expected 4 matched products."
assert len(manual_review) == 3, "Expected 3 manual review products."
assert len(unmatched) == 2, "Expected 2 unmatched products."

assert (
    len(matches) + len(manual_review) + len(unmatched)
    == len(farmer_df)
), "Some farmer products are not classified."

print("\nTEST PASSED: Product matching is working correctly!")