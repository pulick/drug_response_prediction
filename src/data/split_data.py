import pandas as pd
from sklearn.model_selection import train_test_split
import os

# src/data/split_data.py

import pandas as pd
from sklearn.model_selection import train_test_split
import os

def split_and_save(df, target_column):
    """
    Split data into train and test
    Save as CSV files
    """

    # Step 1: Separate features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Step 2: Split 80% train, 20% test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    # Step 3: Create folder if not exists
    os.makedirs("data/processed/train_test_split", exist_ok=True)

    # Step 4: Save all 4 files
    X_train.to_csv("data/processed/train_test_split/X_train.csv", index=False)
    X_test.to_csv("data/processed/train_test_split/X_test.csv", index=False)
    y_train.to_csv("data/processed/train_test_split/y_train.csv", index=False)
    y_test.to_csv("data/processed/train_test_split/y_test.csv", index=False)

    print(f"✅ Train size: {len(X_train)}")
    print(f"✅ Test size: {len(X_test)}")

