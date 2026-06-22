"""
standardization_engine.py

Creates standardized parquet datasets.

Priority:

1. Manual overrides
2. Variable labels
3. Original column names

Output:
data/interim/visit1/*.parquet
data/interim/visit2/*.parquet
"""

import re

import pandas as pd
import pyreadstat

from creditrisk.config import (
    VISIT1_DIR,
    VISIT2_DIR,
    COLUMN_DICTIONARY_PATH,
    MANUAL_COLUMN_OVERRIDES_PATH,
    INTERIM_VISIT1_DIR,
    INTERIM_VISIT2_DIR,
)


class StandardizationEngine:

    def __init__(self):

        self.column_dictionary = pd.read_csv(
            COLUMN_DICTIONARY_PATH
        )

        if MANUAL_COLUMN_OVERRIDES_PATH.exists():

            self.manual_overrides = pd.read_csv(
                MANUAL_COLUMN_OVERRIDES_PATH
            )

        else:

            self.manual_overrides = pd.DataFrame(
                columns=[
                    "original_name",
                    "standard_name"
                ]
            )

    # ==================================================
    # CLEAN TEXT
    # ==================================================

    def to_snake_case(self, text):

        text = str(text).strip().lower()

        text = re.sub(
            r"[^\w\s]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            "_",
            text
        )

        text = re.sub(
            r"_+",
            "_",
            text
        )

        return text.strip("_")

    # ==================================================
    # BUILD MANUAL LOOKUP
    # ==================================================

    def get_manual_lookup(self):

        return dict(
            zip(
                self.manual_overrides[
                    "original_name"
                ],
                self.manual_overrides[
                    "standard_name"
                ]
            )
        )

    # ==================================================
    # BUILD RENAME MAP
    # ==================================================

    def build_rename_map(
        self,
        file_name
    ):

        lookup = self.get_manual_lookup()

        subset = self.column_dictionary[
            self.column_dictionary["file_name"]
            == file_name
        ]

        rename_map = {}

        used_names = set()

        for _, row in subset.iterrows():

            original_name = row[
                "original_name"
            ]

            variable_label = row[
                "variable_label"
            ]

            # ------------------------------
            # Manual Override
            # ------------------------------

            if original_name in lookup:

                standard_name = lookup[
                    original_name
                ]

            # ------------------------------
            # Variable Label
            # ------------------------------

            elif (
                pd.notna(variable_label)
                and str(variable_label).strip()
            ):

                standard_name = (
                    self.to_snake_case(
                        variable_label
                    )
                )

            # ------------------------------
            # Original Name
            # ------------------------------

            else:

                standard_name = (
                    self.to_snake_case(
                        original_name
                    )
                )

            # ------------------------------
            # Duplicate Handling
            # ------------------------------

            base_name = standard_name

            counter = 1

            while standard_name in used_names:

                counter += 1

                standard_name = (
                    f"{base_name}_{counter}"
                )

            used_names.add(
                standard_name
            )

            rename_map[
                original_name
            ] = standard_name

        return rename_map

    # ==================================================
    # PROCESS FILE
    # ==================================================

    def process_file(
        self,
        file_path,
        output_dir
    ):

        print(
            f"Processing {file_path.name}"
        )

        df, _ = pyreadstat.read_sav(
            file_path,
            apply_value_formats=False
        )

        rename_map = self.build_rename_map(
            file_path.name
        )

        df = df.rename(
            columns=rename_map
        )

        output_path = (
            output_dir
            / f"{file_path.stem}.parquet"
        )

        df.to_parquet(
            output_path,
            index=False
        )

        print(
            f"Saved {output_path.name}"
        )

    # ==================================================
    # RUN
    # ==================================================

    def run(self):

        for file_path in sorted(
            VISIT1_DIR.glob("*.sav")
        ):

            self.process_file(
                file_path,
                INTERIM_VISIT1_DIR
            )

        for file_path in sorted(
            VISIT2_DIR.glob("*.sav")
        ):

            self.process_file(
                file_path,
                INTERIM_VISIT2_DIR
            )

        print(
            "\nStandardization complete."
        )


if __name__ == "__main__":

    StandardizationEngine().run()