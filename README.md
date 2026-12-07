# 📦 Product Inventory Automation

A Python-based automation tool for intelligent product matching, Excel catalogue updates, and inventory management.

---

## 📌 Project Overview

Product Inventory Automation automates the process of updating an existing product catalogue using data received from a separate farmer extract Excel file.

The application identifies matching products despite differences in product names, updates product prices and stock quantities, and generates detailed Excel reports.

It uses **Pandas, OpenPyXL, and RapidFuzz** to simplify Excel processing and product matching while keeping uncertain matches separate for manual verification.

---

## ✨ Key Features

- **Excel Data Processing:** Reads and processes multiple Excel files.
- **Intelligent Product Matching:** Uses fuzzy string matching to identify potential product matches.
- **Verified Product Mapping:** Uses manually verified mappings for confirmed products.
- **Manual Review:** Separates uncertain matches for human verification.
- **Inventory Updates:** Updates Sale Price, MRP, and Stock Quantity.
- **Data Validation:** Validates price and stock values before updating.
- **Automated Reporting:** Generates updated Excel files and matching reports.
- **Data Integrity:** Preserves unrelated catalogue fields.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| OpenPyXL | Excel file handling |
| RapidFuzz | Fuzzy string matching |
| Git | Version control |
| GitHub | Source code hosting |

---

## 📂 Project Structure

```text
Product-Inventory-Automation/
│
├── src/
│   ├── main.py                 # Application entry point
│   ├── data_processing.py      # Excel file reading
│   ├── product_matching.py     # Product matching logic
│   ├── excel_updater.py        # Catalogue update operations
│   └── report_generator.py     # Excel report generation
│
├── tests/
│   ├── test_data.py            # Data processing tests
│   ├── test_matching.py        # Product matching tests
│   └── test_updater.py         # Catalogue update tests
│
├── experiments/
│   ├── advanced_matching.py
│   ├── preview_matching.py
│   └── product_audit.py
│
├── requirements.txt            # Project dependencies
├── .gitignore                  # Git excluded files
└── README.md                   # Project documentation
```

**Note:** The `input/`, `output/`, and `venv/` directories are maintained locally and excluded from version control.

---

## ⚙️ How It Works

The application follows a structured workflow to automate product catalogue updates.

### Step 1: Data Extraction

- Read the existing Product Catalogue Excel file.
- Read the Farmer Extract Excel file.
- Load both datasets using Pandas.

### Step 2: Product Matching

- Normalize product names for consistent comparison.
- Identify predefined, manually verified product mappings.
- Use RapidFuzz to identify potential matches.
- Classify products into three categories:

| Category | Description |
|---|---|
| Confirmed Matches | Verified products eligible for automatic updates |
| Manual Review | Potential matches requiring human verification |
| Unmatched | Products without suitable catalogue matches |

### Step 3: Data Validation

- Validate product records before updating.
- Check price and stock values.
- Ensure confirmed product mappings identify unique records.

### Step 4: Catalogue Updating

For confirmed products, the application performs the following operations:

| Catalogue Field | Update Operation |
|---|---|
| Sale Price | Replace with Farmer Extract Sale Price |
| MRP | Replace with Farmer Extract MRP |
| Stock | Add Delivered Pack Count to Existing Stock |

**Stock Calculation:**

`Updated Stock = Existing Stock + Delivered Pack Count`

### Step 5: Report Generation

- Generate the updated product catalogue.
- Generate a separate matching report.
- Include confirmed matches, manual-review suggestions, unmatched products, and update details.

---

## 📊 Execution Results

The application was tested using the following sample dataset:

| Dataset | Total Records |
|---|---:|
| Farmer Extract | 9 |
| Product Catalogue | 814 |

### Product Matching Summary

| Matching Category | Products |
|---|---:|
| Confirmed Matches | 4 |
| Manual Review | 3 |
| Unmatched Products | 2 |
| **Total Processed** | **9** |

### Catalogue Update Summary

| Operation | Result |
|---|---|
| Sale Price Updates | Successful |
| MRP Updates | Successful |
| Stock Calculations | Passed |
| Unrelated Column Preservation | Passed |
| Total Products Updated | 4 |

All four confirmed products were successfully updated. Products requiring manual verification and unmatched products were excluded from automatic updates.

---

## 📁 Generated Outputs

The application generates two Excel files inside the `output/` directory.

### 1. Updated_Product_Details.xlsx

Contains the updated product catalogue with revised Sale Price, MRP, and Stock values for confirmed products.

### 2. Matching_Report.xlsx

Contains five worksheets:

| Worksheet | Description |
|---|---|
| Summary | Overall matching and update statistics |
| Matched Products | Confirmed product mappings |
| Manual Review | Potential matches requiring verification |
| Unmatched Products | Products without suitable matches |
| Update Details | Previous and updated prices and stock values |

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.9 or later
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/KUNJ-CP23/Product-Inventory-Automation.git
cd Product-Inventory-Automation
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
```

### Step 3: Activate the Virtual Environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add Input Excel Files

Create an `input/` directory in the project root and place both required Excel files inside it.

```text
input/
├── Farmer Extract XL.xls
└── Product Details XL.xls
```

### Step 6: Run the Application

Execute the following command from the project root:

```bash
python src/main.py
```

The generated Excel reports will be saved in the `output/` directory.

---

## 🧪 Testing

The project includes separate scripts to validate product matching and catalogue updating operations.

### Run Product Matching Tests

```bash
python tests/test_matching.py
```

Validates:

- Confirmed product mappings.
- Manual-review classification.
- Unmatched product classification.
- Total product classification.

### Run Excel Update Tests

```bash
python tests/test_updater.py
```

Validates:

- Correct Sale Price and MRP updates.
- Stock calculations.
- Successful updates of confirmed products.
- Preservation of unrelated catalogue columns.

---

## ⚠️ Important Considerations

- Fuzzy matching suggestions are not automatically approved.
- Products requiring manual verification are excluded from automatic updates.
- Product mappings should be reviewed whenever the catalogue changes.
- Stock calculations assume delivered pack counts correspond to the catalogue's stock unit.
- Product variants, units, and pack sizes should be verified before approving new mappings.
- Original company Excel files are excluded from the public repository.

---

## 🔮 Future Enhancements

- Improve matching using product categories, units, and pack sizes.
- Introduce configurable similarity thresholds.
- Add automatic input file detection.
- Improve Excel report formatting.
- Expand automated test coverage.
- Implement detailed execution logging.

---

## 💬 Feedback & Suggestions

This project is a learning experience, and I'm continuously working to improve my development and problem-solving skills.

I would genuinely appreciate your feedback, suggestions, and recommendations for improving this project.

If you notice any issues or have ideas for better approaches, feel free to:

- Open an issue.
- Share suggestions for improvement.
- Recommend new features or enhancements.
- Contribute to making the project better.

Every suggestion and piece of feedback is valuable and appreciated. Thank you for taking the time to explore my project!

---
