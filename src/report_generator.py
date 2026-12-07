import os
import pandas as pd


def generate_reports(
    updated_df,
    matches,
    manual_review,
    unmatched,
    update_log,
    output_dir="output"
):
    """
    Generate the updated catalogue and matching report.
    """

    # Create output folder if it does not exist
    os.makedirs(output_dir, exist_ok=True)

    # Define output file paths
    updated_file = os.path.join(
        output_dir,
        "Updated_Product_Details.xlsx"
    )

    report_file = os.path.join(
        output_dir,
        "Matching_Report.xlsx"
    )

    # Convert results into DataFrames
    matched_df = pd.DataFrame(matches)
    unmatched_df = pd.DataFrame(unmatched)
    update_df = pd.DataFrame(update_log)

    # Convert manual review suggestions into readable rows
    review_records = []

    for item in manual_review:

        suggestions = item["suggested_matches"]

        for suggestion in suggestions:

            review_records.append({
                "Farmer Product": item["farmer_product"],
                "Suggested Catalogue Product": suggestion["catalogue_product"],
                "Variant": suggestion["variant"],
                "Product ID": suggestion["product_id"],
                "Unit": suggestion["unit"],
                "Quantity": suggestion["quantity"],
                "Similarity Score": suggestion["similarity_score"],
                "Review Status": "Pending Verification"
            })

    review_df = pd.DataFrame(review_records)

    # Create matching summary
    summary_df = pd.DataFrame({
        "Metric": [
            "Total Farmer Products",
            "Confirmed Matches",
            "Manual Review Required",
            "Unmatched Products",
            "Successfully Updated Products"
        ],
        "Count": [
            len(matches) + len(manual_review) + len(unmatched),
            len(matches),
            len(manual_review),
            len(unmatched),
            len(update_log)
        ]
    })

    # Save updated catalogue
    updated_df.to_excel(
        updated_file,
        index=False,
        engine="openpyxl"
    )

    # Generate matching report
    with pd.ExcelWriter(
        report_file,
        engine="openpyxl"
    ) as writer:

        summary_df.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

        matched_df.to_excel(
            writer,
            sheet_name="Matched Products",
            index=False
        )

        review_df.to_excel(
            writer,
            sheet_name="Manual Review",
            index=False
        )

        unmatched_df.to_excel(
            writer,
            sheet_name="Unmatched Products",
            index=False
        )

        update_df.to_excel(
            writer,
            sheet_name="Update Details",
            index=False
        )

    # Display generated file locations
    print("\n========== REPORT GENERATION ==========")

    print("Updated Catalogue:", updated_file)
    print("Matching Report:", report_file)

    print("\nReports generated successfully!")