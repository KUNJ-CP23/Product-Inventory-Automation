from rapidfuzz import process, fuzz


# Manually verified product mappings
PRODUCT_MAPPINGS = {
    "palak": {
        "product_id": "5",
        "reason": "Exact product match; Bundle unit is compatible."
    },

    "yellow capsicum": {
        "product_id": "0x4r",
        "reason": "Exact product match; 250 gm pack-size is compatible."
    },

    "raw banana": {
        "product_id": "15",
        "reason": "Product name and Piece unit match."
    },

    "papaya": {
        "product_id": "111",
        "reason": "Approved approximate match: 950-1050 gm piece treated as 1 kg."
    }
}


# Minimum similarity score for manual review suggestions
REVIEW_THRESHOLD = 55


def normalize_name(name):
    """
    Convert product names into a standard format.
    """

    if not isinstance(name, str):
        return ""

    return " ".join(name.lower().strip().split())


def match_products(farmer_df, catalogue_df):
    """
    Match farmer products with catalogue products.

    Returns:
        matches: Confirmed product matches.
        manual_review: Possible matches requiring verification.
        unmatched: Products without credible suggestions.
    """

    matches = []
    manual_review = []
    unmatched = []

    # Create searchable catalogue product names
    catalogue_records = []

    for _, row in catalogue_df.iterrows():

        parent_name = str(row["parent_product_name"])

        child_name = str(row["child_product_name"])

        combined_name = normalize_name(
            parent_name + " " + child_name
        )

        catalogue_records.append({
            "product_id": str(row["product_id"]),
            "parent_name": parent_name,
            "child_name": child_name,
            "combined_name": combined_name,
            "unit": row["unit"],
            "quantity": row["quantity"]
        })

    # Process every farmer product
    for _, farmer_row in farmer_df.iterrows():

        farmer_name = farmer_row["Product name"]

        normalized_name = normalize_name(farmer_name)

        # Step 1: Check manually confirmed mappings
        mapping = PRODUCT_MAPPINGS.get(normalized_name)

        if mapping is not None:

            product_id = mapping["product_id"]

            catalogue_match = catalogue_df[
                catalogue_df["product_id"].astype(str) == product_id
            ]

            # Confirm that the product ID exists exactly once
            if len(catalogue_match) == 1:

                matches.append({
                    "farmer_product": farmer_name,
                    "product_id": product_id,
                    "reason": mapping["reason"]
                })

                continue

        # Step 2: Search for possible catalogue matches
        candidate_names = [
            record["combined_name"]
            for record in catalogue_records
        ]

        suggestions = process.extract(
            normalized_name,
            candidate_names,
            scorer=fuzz.token_set_ratio,
            limit=3
        )

        # Step 3: Keep candidates above the review threshold
        possible_matches = []

        for candidate_name, score, index in suggestions:

            if score >= REVIEW_THRESHOLD:

                candidate = catalogue_records[index]

                possible_matches.append({
                    "product_id": candidate["product_id"],
                    "catalogue_product": candidate["parent_name"],
                    "variant": candidate["child_name"],
                    "unit": candidate["unit"],
                    "quantity": candidate["quantity"],
                    "similarity_score": round(score, 2)
                })

        # Step 4: Classify the product
        if possible_matches:

            manual_review.append({
                "farmer_product": farmer_name,
                "suggested_matches": possible_matches,
                "reason": "Possible catalogue matches require manual verification."
            })

        else:

            unmatched.append({
                "farmer_product": farmer_name,
                "reason": "No candidate found above the similarity threshold."
            })

    return matches, manual_review, unmatched