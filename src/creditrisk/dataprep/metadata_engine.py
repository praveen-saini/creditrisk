"""
metadata_engine.py

Build metadata assets from NSS .sav files.

Outputs:
---------
metadata/
├── dataset_catalog.csv
├── data_dictionary.csv
├── column_dictionary.csv
└── value_dictionary.csv
"""


from pathlib import Path

import pandas as pd
import pyreadstat


from creditrisk.config import (
    VISIT1_DIR,
    VISIT2_DIR,
    DATASET_CATALOG_PATH,
    DATA_DICTIONARY_PATH,
    COLUMN_DICTIONARY_PATH,
    VALUE_DICTIONARY_PATH,
    COLUMN_LABELSET_MAPPING_PATH,
    VARIABLE_VALUE_DICTIONARY_PATH,
)


class MetadataEngine:

    def __init__(self):

        self.catalog_rows = []
        self.dictionary_rows = []
        self.column_rows = []
        self.value_rows = []
        self.labelset_rows = []
        self.variable_value_rows = []

    # =====================================================
    # DISCOVER FILES
    # =====================================================

    def get_all_sav_files(self):

        files = []

        files.extend(VISIT1_DIR.glob("*.sav"))
        files.extend(VISIT2_DIR.glob("*.sav"))

        return sorted(files)

    # =====================================================
    # ROLE DETECTION
    # =====================================================

    def detect_column_role(self, series, column_name):

        col = column_name.lower()

        if (
            "id" in col
            or "key" in col
            or col.endswith("_id")
        ):
            return "identifier"

        if pd.api.types.is_numeric_dtype(series):

            if series.nunique(dropna=True) > 20:
                return "numeric"

            return "categorical"

        return "categorical"

    # =====================================================
    # PROCESS SINGLE FILE
    # =====================================================

    def process_file(self, file_path: Path):

        print(f"Processing: {file_path.name}")

        df, meta = pyreadstat.read_sav(
            file_path,
            apply_value_formats=False
        )

        for column_name, mapping in (
            meta.variable_value_labels.items()
        ):

            for code, meaning in mapping.items():

                self.variable_value_rows.append({

                    "file_name":
                        file_path.name,

                    "dataset":
                        file_path.stem,

                    "visit":
                        file_path.parent.name,

                    "column_name":
                        column_name,

                    "variable_label":
                        meta.column_names_to_labels.get(
                            column_name,
                            ""
                        ),

                    "code":
                        code,

                    "meaning":
                meaning
        })

        # -------------------------------------------------
        # Column -> Label Set Mapping
        # -------------------------------------------------

        for column_name, label_set in (
            meta.variable_to_label.items()
        ):

            self.labelset_rows.append({

                "file_name":
                    file_path.name,

                "dataset":
                    file_path.stem,

                "visit":
                    file_path.parent.name,

                "column_name":
                    column_name,

                "label_set":
                    label_set
            })

        # -------------------------------------------------
        # Dataset Catalog
        # -------------------------------------------------

        self.catalog_rows.append({

            "visit": file_path.parent.name,

            "dataset": file_path.stem,

            "file_name": file_path.name,

            "rows": len(df),

            "columns": len(df.columns),

            "memory_usage_mb": round(
                df.memory_usage(deep=True).sum()
                / 1024**2,
                2
            )
        })

        # -------------------------------------------------
        # Column Metadata
        # -------------------------------------------------

        for col in df.columns:

            variable_label = (
                meta.column_names_to_labels.get(
                    col,
                    ""
                )
            )

            # ---------------------------------------------
            # Sample Values
            # ---------------------------------------------

            try:

                sample_values = (
                    df[col]
                    .dropna()
                    .astype(str)
                    .unique()[:5]
                )

                sample_values = " | ".join(
                    map(str, sample_values)
                )

            except Exception:

                sample_values = ""

            # ---------------------------------------------
            # Min / Max
            # ---------------------------------------------

            if pd.api.types.is_numeric_dtype(df[col]):

                min_value = df[col].min()

                max_value = df[col].max()

            else:

                min_value = None
                max_value = None

            # ---------------------------------------------
            # Column Role
            # ---------------------------------------------

            column_role = self.detect_column_role(
                df[col],
                col
            )

            # ---------------------------------------------
            # Primary Key Detection
            # ---------------------------------------------

            is_primary_key = (
                df[col].nunique(dropna=False)
                == len(df)
            )

            # ---------------------------------------------
            # Data Dictionary Row
            # ---------------------------------------------

            self.dictionary_rows.append({

                "visit": file_path.parent.name,

                "dataset": file_path.stem,

                "file_name": file_path.name,

                "column_name": col,

                "variable_label": variable_label,

                "column_role": column_role,

                "is_primary_key": is_primary_key,

                "dtype": str(df[col].dtype),

                "null_pct": round(
                    df[col].isna().mean() * 100,
                    2
                ),

                "unique_values": df[col].nunique(
                    dropna=True
                ),

                "sample_values": sample_values,

                "min_value": min_value,

                "max_value": max_value
            })

            # ---------------------------------------------
            # Column Dictionary Row
            # ---------------------------------------------

            self.column_rows.append({

                "file_name": file_path.name,

                "original_name": col,

                "variable_label": variable_label,

                "column_role": column_role,

                "suggested_name": ""
            })

        # -------------------------------------------------
        # Value Labels
        # -------------------------------------------------

        for label_set, mapping in meta.value_labels.items():

            for code, meaning in mapping.items():

                self.value_rows.append({

                    "file_name": file_path.name,

                    "dataset": file_path.stem,

                    "visit": file_path.parent.name,

                    "label_set": label_set,

                    "code": code,

                    "meaning": meaning
                })

    # =====================================================
    # SAVE OUTPUTS
    # =====================================================

    def save_outputs(self):

        pd.DataFrame(
            self.catalog_rows
        ).to_csv(
            DATASET_CATALOG_PATH,
            index=False
        )

        pd.DataFrame(
            self.dictionary_rows
        ).to_csv(
            DATA_DICTIONARY_PATH,
            index=False
        )

        (
           pd.DataFrame(
               self.column_rows
           ).to_csv(
               COLUMN_DICTIONARY_PATH,
               index=False
           )
        )

        pd.DataFrame(
            self.value_rows
        ).to_csv(
            VALUE_DICTIONARY_PATH,
            index=False
        )

        pd.DataFrame(
            self.labelset_rows
        ).to_csv(
            COLUMN_LABELSET_MAPPING_PATH,
            index=False
        )

        pd.DataFrame(
            self.variable_value_rows
        ).to_csv(
            VARIABLE_VALUE_DICTIONARY_PATH,
            index=False
        )

    # =====================================================
    # MAIN
    # =====================================================

    def run(self):

        files = self.get_all_sav_files()

        print(
            f"\nFound {len(files)} SAV files\n"
        )

        for file_path in files:

            self.process_file(file_path)

        self.save_outputs()

        print("\nMetadata generation complete.")

        print(
            f"Datasets processed : {len(files)}"
        )

        print(
            f"Catalog rows       : {len(self.catalog_rows)}"
        )

        print(
            f"Dictionary rows    : {len(self.dictionary_rows)}"
        )

        print(
            f"Value label rows   : {len(self.value_rows)}"
        )

        print(
            f"Variable value rows: {len(self.variable_value_rows)}"
        )


if __name__ == "__main__":

    MetadataEngine().run()