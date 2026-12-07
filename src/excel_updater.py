import pandas as pd
from product_matching import normalize_name


def update_catalogue(farmer_df, catalogue_df, matches):
    """
    Update Sale Price, MRP and Stock for confirmed products.
    """

    # Create a copy of the original catalogue
    updated_df = catalogue_df.copy()

    # Store details of all updates
    update_log = []

    # Process each confirmed product match
    for match in matches:

        farmer_name = match["farmer_product"]
        product_id = match["product_id"]

        # Find the corresponding product in Farmer Extract
        farmer_rows = farmer_df[
            farmer_df["Product name"].apply(normalize_name)
            == normalize_name(farmer_name)
        ]

        # Find the corresponding product in Product Catalogue
        catalogue_rows = updated_df[
            updated_df["product_id"].astype(str) == str(product_id)
        ]

        # Ensure both records exist exactly once
        if len(farmer_rows) != 1 or len(catalogue_rows) != 1:
            raise ValueError(
                f"Could not uniquely identify records for {farmer_name}"
            )

        # Get the matching rows
        farmer_row = farmer_rows.iloc[0]
        catalogue_index = catalogue_rows.index[0]

        # Get updated prices from Farmer Extract
        new_sale_price = pd.to_numeric(
            farmer_row["Sale Price"], errors="coerce"
        )

        new_mrp = pd.to_numeric(
            farmer_row["MRP"], errors="coerce"
        )

        # Get delivered number of packs
        delivered_packs = pd.to_numeric(
            farmer_row["Count of Pack"], errors="coerce"
        )

        # Get existing catalogue values
        old_sale_price = updated_df.at[catalogue_index, "price"]
        old_mrp = updated_df.at[catalogue_index, "mrp_price"]

        existing_stock = pd.to_numeric(
            updated_df.at[catalogue_index, "stock"], errors="coerce"
        )

        # Validate prices and stock values
        if pd.isna(new_sale_price) or pd.isna(new_mrp):
            raise ValueError(f"Invalid price data for {farmer_name}")

        if pd.isna(delivered_packs) or delivered_packs < 0:
            raise ValueError(f"Invalid delivered packs for {farmer_name}")

        if pd.isna(existing_stock) or existing_stock < 0:
            raise ValueError(f"Invalid existing stock for {farmer_name}")

        # Calculate updated stock
        new_stock = existing_stock + delivered_packs

        # Update Sale Price
        updated_df.at[catalogue_index, "price"] = new_sale_price

        # Update MRP
        updated_df.at[catalogue_index, "mrp_price"] = new_mrp

        # Update Stock Quantity
        updated_df.at[catalogue_index, "stock"] = new_stock

        # Record old and new values for reporting
        update_log.append({
            "farmer_product": farmer_name,
            "product_id": product_id,
            "old_sale_price": old_sale_price,
            "new_sale_price": new_sale_price,
            "old_mrp": old_mrp,
            "new_mrp": new_mrp,
            "old_stock": existing_stock,
            "delivered_packs": delivered_packs,
            "new_stock": new_stock
        })

    # Return updated catalogue and update details
    return updated_df, update_log