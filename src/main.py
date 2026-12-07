from data_processing import read_excel_file
from product_matching import match_products
from excel_updater import update_catalogue
from report_generator import generate_reports


def main():

    print("\n====================================")
    print("   PRODUCT INVENTORY AUTOMATION")
    print("====================================")

    # Step 1: Read input Excel files
    print("\nStep 1: Reading Excel files...")

    farmer_df = read_excel_file(
        "input/Farmer Extract XL.xls"
    )

    catalogue_df = read_excel_file(
        "input/Product Details XL.xls"
    )

    print("Farmer Extract loaded:", len(farmer_df), "records")
    print("Product Catalogue loaded:", len(catalogue_df), "records")

    # Step 2: Match farmer products with catalogue products
    print("\nStep 2: Matching products...")

    matches, manual_review, unmatched = match_products(
        farmer_df,
        catalogue_df
    )

    print("Matched Products:", len(matches))
    print("Unmatched Products:", len(unmatched))

    # Step 3: Update product catalogue
    print("\nStep 3: Updating product catalogue...")

    updated_df, update_log = update_catalogue(
        farmer_df,
        catalogue_df,
        matches
    )

    print("Successfully Updated:", len(update_log), "products")

    # Step 4: Generate Excel reports
    print("\nStep 4: Generating Excel reports...")

    generate_reports(
        updated_df,
        matches,
        manual_review,
        unmatched,
        update_log
    )

    # Step 5: Display final summary
    print("\n====================================")
    print("          FINAL SUMMARY")
    print("====================================")

    print("Total Farmer Products:", len(farmer_df))
    # print("Matched Products:", len(matches))
    # print("Unmatched Products:", len(unmatched))
    # print("Updated Products:", len(update_log))
    print("Matched Products:", len(matches))
    print("Manual Review Products:", len(manual_review))
    print("Unmatched Products:", len(unmatched))

    print("\nAutomation completed successfully!")


# Execute the main function
if __name__ == "__main__":
    main()