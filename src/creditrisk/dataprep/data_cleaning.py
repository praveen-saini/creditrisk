"""
data_cleaning.py

Conservative cleaning layer.

Actions:
---------
1. Remove fully empty columns
2. Remove duplicate rows
3. Standardize identifier columns
4. Save cleaned parquet files
5. Generate cleaning report
"""

import pandas as pd

from creditrisk.config import (
    INTERIM_VISIT1_DIR,
    INTERIM_VISIT2_DIR,
    CLEANED_VISIT1_DIR,
    CLEANED_VISIT2_DIR,
    CLEANING_REPORT_PATH,
)


class DataCleaner:

    def __init__(self):

        self.report_rows = []

    # ==========================================
    # CLEAN SINGLE DATASET
    # ==========================================

    def clean_dataset(
        self,
        file_path,
        output_dir
    ):

        print(f"Cleaning {file_path.name}")

        df = pd.read_parquet(file_path)

        rows_before = len(df)
        cols_before = len(df.columns)

        # --------------------------------------
        # Remove fully empty columns
        # --------------------------------------

        empty_columns = df.columns[
            df.isna().all()
        ].tolist()

        df = df.drop(
            columns=empty_columns
        )

        # --------------------------------------
        # Remove exact duplicate rows
        # --------------------------------------

        duplicates_removed = (
            df.duplicated().sum()
        )

        df = df.drop_duplicates()

        # --------------------------------------
        # Standardize identifier columns
        # --------------------------------------

        id_columns = [

            col

            for col in df.columns

            if (
                "id" in col.lower()
                or col.endswith("_code")
            )
        ]

        for col in id_columns:

            df[col] = (
                df[col]
                .astype(str)
                .str.strip()
            )

        rows_after = len(df)
        cols_after = len(df.columns)

        # --------------------------------------
        # Save cleaned file
        # --------------------------------------

        output_path = (
            output_dir
            / file_path.name
        )

        df.to_parquet(
            output_path,
            index=False
        )

        # --------------------------------------
        # Report
        # --------------------------------------

        self.report_rows.append({

            "visit":
                file_path.parent.name,

            "dataset":
                file_path.stem,

            "rows_before":
                rows_before,

            "rows_after":
                rows_after,

            "duplicates_removed":
                duplicates_removed,

            "columns_before":
                cols_before,

            "columns_after":
                cols_after,

            "empty_columns_removed":
                len(empty_columns)
        })

    # ==========================================
    # SAVE REPORT
    # ==========================================

    def save_report(self):

        pd.DataFrame(
            self.report_rows
        ).to_csv(
            CLEANING_REPORT_PATH,
            index=False
        )

    # ==========================================
    # RUN
    # ==========================================

    def run(self):

        visit1_files = sorted(
            INTERIM_VISIT1_DIR.glob(
                "*.parquet"
            )
        )

        visit2_files = sorted(
            INTERIM_VISIT2_DIR.glob(
                "*.parquet"
            )
        )

        for file_path in visit1_files:

            self.clean_dataset(
                file_path,
                CLEANED_VISIT1_DIR
            )

        for file_path in visit2_files:

            self.clean_dataset(
                file_path,
                CLEANED_VISIT2_DIR
            )

        self.save_report()

        print(
            "\nCleaning complete."
        )


if __name__ == "__main__":

    DataCleaner().run()