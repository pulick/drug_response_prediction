import pandas as pd
import os

# ============================================================
# FUNCTION 1 - CLEAN GENE EXPRESSION DATA
# ============================================================

def clean_gene_expression(file_path, sep=","):

    print("=== Cleaning Gene Expression Data ===")

    # Step 1: Read file
    print("Step 1: Reading file...")
    df = pd.read_csv(file_path, sep=sep)
    print(f"Original shape: {df.shape}")

    # Step 2: Drop transcript_ids
    if 'transcript_ids' in df.columns:
        df = df.drop(columns=['transcript_ids'])

    # Step 3: Set gene_id as index
    df = df.set_index('gene_id')

    # Step 4: Clean gene IDs
    df.index = df.index.str.split('.').str[0]

    # Step 5: Convert to numeric
    df = df.apply(pd.to_numeric, errors='coerce')

    # Step 6: Fill missing values
    print(f"Missing before: {df.isna().sum().sum()}")
    df = df.fillna(df.mean())
    print(f"Missing after: {df.isna().sum().sum()}")

    # Step 7: Transpose
    df = df.T
    print(f"Shape after transpose: {df.shape}")

    # Step 8: Clean cell line names
    df.index = df.index.str.split('_').str[0]

    # Step 9: Filter low expression genes
    low_expr = (df < 1).sum() / df.shape[0]
    df = df.loc[:, low_expr <= 0.75]
    print(f"After expression filter: {df.shape}")

    # Step 10: Keep top 3000 high variance genes
    print("Selecting top 3000 variable genes...")
    variance = df.var().sort_values(ascending=False)
    top_genes = variance.head(3000).index
    df = df[top_genes]
    print(f"After variance selection: {df.shape}")

    # Step 11: Normalize
    df = (df - df.mean()) / df.std()

    # Step 12: Reset index
    df = df.reset_index().rename(columns={'index': 'cell_line'})

    # Step 13: Final cleaning of names
    df['cell_line'] = df['cell_line'].apply(clean_name)

    print("\nGene expression cleaned ✅")
    print(f"Final shape: {df.shape}")

    return df


# ============================================================
# FUNCTION 2 - CLEAN IC50 DATA
# ============================================================

def clean_ic50_data(file_path):

    print("\n=== Cleaning IC50 Data ===")

    # Step 1: Read file
    if file_path.endswith('.xlsx'):
        df = pd.read_excel(file_path)
    else:
        df = pd.read_csv(file_path)

    print(f"Original shape: {df.shape}")

    # Step 2: Keep useful columns
    df = df[[
        'CELL_LINE_NAME',
        'CANCER_TYPE',
        'DRUG_NAME',
        'PUTATIVE_TARGET',
        'PATHWAY_NAME',
        'LN_IC50',
        'AUC'
    ]]

    # Step 3: Remove missing
    df = df.dropna()

    # Step 4: Rename
    df = df.rename(columns={
        'CELL_LINE_NAME': 'patient_id',
        'CANCER_TYPE': 'cancer_type',
        'DRUG_NAME': 'drug_name',
        'PUTATIVE_TARGET': 'target_gene',
        'PATHWAY_NAME': 'pathway_name',
        'LN_IC50': 'ic50_value',
        'AUC': 'auc'
    })

    # Step 5: Add sensitivity label
    df['sensitivity'] = df['ic50_value'].apply(
        lambda x: 'Sensitive' if x < 3 else 'Resistant'
    )

    # Step 6: Clean names
    df['cell_line_clean'] = df['patient_id'].apply(clean_name)

    print("\nIC50 cleaned ✅")
    print(f"Final shape: {df.shape}")

    return df


# ============================================================
# HELPER FUNCTION
# ============================================================

def clean_name(name):
    name = str(name)
    return name.replace('-', '').replace('.', '').replace(' ', '').upper()


# ============================================================
# MATCH CELL LINES
# ============================================================

def match_cell_lines(ic50_df, gene_df):

    print("\n=== Matching Cell Lines ===")

    gdsc = set(ic50_df['cell_line_clean'])
    ccle = set(gene_df['cell_line'])

    matches = gdsc.intersection(ccle)
    print(f"Matches found: {len(matches)}")

    ic50_matched = ic50_df[
        ic50_df['cell_line_clean'].isin(matches)
    ]

    print(f"Rows after match: {len(ic50_matched)}")

    return ic50_matched


# ============================================================
# MERGE DATASETS
# ============================================================

def merge_datasets(ic50_df, gene_df):

    print("\n=== Merging Datasets ===")

    ic50_df = match_cell_lines(ic50_df, gene_df)

    merged = ic50_df.merge(
        gene_df,
        left_on='cell_line_clean',
        right_on='cell_line',
        how='inner'
    )

    print("\nDatasets merged ✅")
    print(f"Shape: {merged.shape}")

    return merged


# ============================================================
# SAVE SUMMARY
# ============================================================

def save_summary(df):

    print("\n=== Saving Summary ===")

    summary = df[[
        'cell_line_clean',
        'cancer_type',
        'drug_name',
        'target_gene',
        'pathway_name',
        'ic50_value',
        'auc',
        'sensitivity'
    ]]

    os.makedirs("data/processed", exist_ok=True)

    summary.to_csv(
        "data/processed/merged_summary.csv",
        index=False
    )

    print("Summary saved ✅")
    print(f"Summary shape: {summary.shape}")

    return summary