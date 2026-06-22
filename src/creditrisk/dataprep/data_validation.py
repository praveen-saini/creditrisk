"""
data_validation.py

Validates standardized parquet datasets.

Produces:
---------
reports/
├── validation_summary.csv
└── column_quality.csv

No cleaning is performed.
Only auditing.
"""

import pandas as pd

from creditrisk.config import (
    INTERIM_VISIT1_DIR,
    INTERIM_VISIT2_DIR,
    VALIDATION_SUMMARY_PATH,
    COLUMN_QUALITY_PATH,
)


class DataValidator:

    def __init__(self):

        self.summary_rows = []
        self.column_rows = []

    # ==========================================
    # DATASET VALIDATION
    # ==========================================

    def validate_dataset(self, file_path):

        print(f"Validating {file_path.name}")

        df = pd.read_parquet(file_path)

        duplicate_rows = (
            df.duplicated().sum()
        )

        self.summary_rows.append({

            "visit": file_path.parent.name,

            "dataset": file_path.stem,

            "rows": len(df),

            "columns": len(df.columns),

            "duplicate_rows": duplicate_rows
        })

        # --------------------------------------
        # COLUMN QUALITY
        # --------------------------------------

        for col in df.columns:

            self.column_rows.append({

                "visit": file_path.parent.name,

                "dataset": file_path.stem,

                "column": col,

                "dtype": str(df[col].dtype),

                "null_pct": round(
                    df[col].isna().mean() * 100,
                    2
                ),

                "unique_values": df[col].nunique(
                    dropna=True
                )
            })

    # ==========================================
    # SAVE REPORTS
    # ==========================================

    def save_reports(self):

        pd.DataFrame(
            self.summary_rows
        ).to_csv(
            VALIDATION_SUMMARY_PATH,
            index=False
        )

        pd.DataFrame(
            self.column_rows
        ).to_csv(
            COLUMN_QUALITY_PATH,
            index=False
        )

    # ==========================================
    # RUN
    # ==========================================

    def run(self):

        files = []

        files.extend(
            sorted(
                INTERIM_VISIT1_DIR.glob(
                    "*.parquet"
                )
            )
        )

        files.extend(
            sorted(
                INTERIM_VISIT2_DIR.glob(
                    "*.parquet"
                )
            )
        )

        print(
            f"\nFound {len(files)} parquet datasets\n"
        )

        for file_path in files:

            self.validate_dataset(
                file_path
            )

        self.save_reports()

        print(
            "\nValidation complete."
        )

        print(
            f"Datasets checked : {len(files)}"
        )

        print(
            f"Summary rows     : {len(self.summary_rows)}"
        )

        print(
            f"Column rows      : {len(self.column_rows)}"
        )


if __name__ == "__main__":

    DataValidator().run()