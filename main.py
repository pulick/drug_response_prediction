from src.data.preprocess import (
    clean_gene_expression,
    clean_ic50_data,
    merge_datasets,
    save_summary
)

from src.data.load_data import load_csv_to_mysql


if __name__ == "__main__":

    print("=== Day 2: Data Pipeline ===")

    # ========================================================
    # Step 1: Gene Expression
    # ========================================================
    print("\n--- Step 1: Gene Expression ---")

    gene_df = clean_gene_expression(
        "data/raw/ccle_expression.csv",
        sep="\t"
    )

    gene_df.to_csv(
        "data/processed/gene_features.csv",
        index=False
    )

    # ========================================================
    # Step 2: IC50 Data
    # ========================================================
    print("\n--- Step 2: IC50 Data ---")

    ic50_df = clean_ic50_data(
        "data/raw/GDSC2_fitted_dose_response_27Oct23.xlsx"
    )

    # ========================================================
    # Step 3: Merge
    # ========================================================
    print("\n--- Step 3: Merging ---")

    merged_df = merge_datasets(ic50_df, gene_df)

    print("Saving merged dataset...")
    merged_df.to_csv(
        "data/processed/merged_dataset.csv",
        index=False
    )

    # ========================================================
    # Step 4: Save Summary
    # ========================================================
    print("\n--- Step 4: Summary ---")

    summary_df = save_summary(merged_df)

    # ========================================================
    # Step 5: Load to MySQL (SAFE)
    # ========================================================
    print("\n--- Step 5: MySQL Load ---")

    load_csv_to_mysql(
        "data/processed/merged_summary.csv",
        "ic50_values"
    )

    print("\n Complete!")