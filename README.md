Product Inventory Automation

1. Project Overview

Product Inventory Automation is a Python-based application designed to automate product catalogue updates using data received from a farmer extract Excel file.

The application compares product names from two Excel files, identifies matching products, updates their prices and stock quantities, and generates reports for unmatched products and products requiring manual verification.

The objective is to reduce manual Excel work, improve data consistency, and make the inventory update process reusable.

2. Problem Statement

The company maintains an existing product catalogue containing product details, prices, and stock quantities.

Farmers provide a separate Excel file containing updated product prices and delivered quantities. However, product names may differ between the two files because of spelling variations, different wording, or differences in word order.

Manually identifying and updating these records can be time-consuming and may lead to errors.

This project automates the matching, updating, and reporting process while keeping uncertain matches separate for manual verification.

3. Technologies Used

* Python 3.9
* Pandas – Excel data handling and processing
* OpenPyXL – Reading and writing Excel files
* RapidFuzz – Fuzzy string matching
* VS Code – Development environment
* Git and GitHub – Version control

4. Key Features

* Reads the farmer extract and existing product catalogue.
* Normalizes product names before comparison.
* Uses manually verified mappings for confirmed products.
* Uses fuzzy matching to suggest possible matches.
* Separates products into confirmed matches, manual review, and unmatched categories.
* Updates Sale Price and MRP for confirmed products.
* Adds delivered pack counts to existing stock.
* Validates important price and stock values before updating.
* Preserves unrelated catalogue data fields.
* Generates Excel reports containing matching results and update details.

5. Product Matching Approach

The application follows a three-category matching approach.

A. Confirmed Matches

Products with verified mappings are approved for automatic updates.

B. Manual Review

RapidFuzz compares product names and identifies possible catalogue matches.

These suggestions are not automatically approved. They are included in a separate report for manual verification.

C. Unmatched Products

Products without suitable suggestions are listed separately.

This approach reduces the risk of incorrect catalogue updates caused by relying entirely on similarity scores.

6. Excel Update Logic

For confirmed products, the application performs the following operations:

* Sale Price: Replaced with the Sale Price from the farmer extract.
* MRP: Replaced with the MRP from the farmer extract.
* Stock: Existing stock is increased by the delivered pack count.

Stock calculation:

Updated Stock = Existing Stock + Delivered Pack Count

The delivered pack count is used to align the stock update with the catalogue’s product-pack variant. This assumes that the pack count represents the inventory units tracked by the catalogue.

Products requiring manual verification or classified as unmatched are not updated.

7. Project Structure

Product_Inventory_Automation/
│
├── input/
│   ├── Product Details XL.xls
│   └── Farmer Extract XL.xls
│
├── output/
│   ├── Updated_Product_Details.xlsx
│   └── Matching_Report.xlsx
│
├── src/
│   ├── main.py
│   ├── data_processing.py
│   ├── product_matching.py
│   ├── excel_updater.py
│   ├── report_generator.py
│   ├── test_data.py
│   ├── preview_matching.py
│   ├── advanced_matching.py
│   ├── product_audit.py
│   ├── test_matching.py
│   └── test_updater.py
│
├── requirements.txt
├── .gitignore
└── README.md

8. Installation and Setup

Prerequisites

* Python 3.9 or later
* pip
* Git

Step 1: Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Product_Inventory_Automation

Step 2: Create a virtual environment

python3 -m venv venv

Step 3: Activate the virtual environment

For macOS/Linux:

source venv/bin/activate

For Windows:

venv\Scripts\activate

Step 4: Install dependencies

pip install -r requirements.txt

Step 5: Add input files

Place the two required Excel files inside the input/ folder:

* Product Details XL.xls
* Farmer Extract XL.xls

Step 6: Run the automation

python src/main.py

9. Generated Outputs

The application generates two Excel files inside the output/ directory.

Updated_Product_Details.xlsx

Contains the updated product catalogue with confirmed product updates.

Matching_Report.xlsx

Contains five worksheets:

1. Summary – Overall matching and update counts.
2. Matched Products – Confirmed product mappings.
3. Manual Review – Suggested matches requiring verification.
4. Unmatched Products – Products without suitable matches.
5. Update Details – Previous and updated prices and stock values.

10. Validation and Testing

The project includes separate scripts for testing the matching and updating logic.

Run matching tests:

python src/test_matching.py

Run catalogue update tests:

python src/test_updater.py

The update tests verify stock calculations and check that unrelated catalogue columns remain unchanged.

11. Current Test Results

The current sample dataset contains:

* Farmer Extract: 9 products
* Product Catalogue: 814 products

The latest execution produced:

Result	Count
Confirmed Matches	4
Manual Review	3
Unmatched Products	2
Successfully Updated	4

All 9 farmer products were classified into one of the three matching categories.

12. Important Notes and Limitations

* Manual-review suggestions must be verified before being approved.
* Product similarity alone does not guarantee that product variants or units are equivalent.
* Confirmed mappings should be reviewed when the catalogue changes.
* The current stock calculation assumes that delivered pack counts correspond to the catalogue’s stock unit.
* The output is generated as a new Excel workbook; original workbook formatting and unsupported Excel features may not be retained.
* Original company input files should not be committed to a public GitHub repository.

13. Future Improvements

* Improve product matching using unit, category, and pack-size validation.
* Add configurable matching thresholds.
* Support automatic detection of new input files.
* Add more comprehensive automated tests.
* Improve Excel report formatting.
* Add logging and error-handling enhancements.