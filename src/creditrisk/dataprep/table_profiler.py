"""
table_profiler.py

Profiles all standardized datasets and determines
their grain (household-level vs repeated-level).
"""

import pandas as pd

from creditrisk.config import (
    INTERIM_VISIT1_DIR,
    INTERIM_VISIT2_DIR,
    TABLE_PROFILE_PATH,
)


class TableProfiler:

    def __init__(self):

        self.rows = []

    # ==================================================
    # PROFILE SINGLE DATASET
    # ==================================================

    def profile_dataset(self, file_path):

        print(f"Profiling {file_path.name}")

        df = pd.read_parquet(file_path)

        row_count = len(df)

        if "household_id" in df.columns:

            unique_households = (
                df["household_id"]
                .nunique()
            )

            rows_per_household = round(
                row_count / unique_households,
                2
            )

            if row_count == unique_households:

                grain = "household"

            else:

                grain = "repeated"

        else:

            unique_households = None

            rows_per_household = None

            grain = "unknown"

        self.rows.append({

            "visit": file_path.parent.name,

            "dataset": file_path.stem,

            "rows": row_count,

            "unique_households":
                unique_households,

            "rows_per_household":
                rows_per_household,

            "grain":
                grain
        })

    # ==================================================
    # SAVE
    # ==================================================

    def save(self):

        pd.DataFrame(
            self.rows
        ).to_csv(
            TABLE_PROFILE_PATH,
            index=False
        )

    # ==================================================
    # RUN
    # ==================================================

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
            f"\nFound {len(files)} datasets\n"
        )

        for file_path in files:

            self.profile_dataset(
                file_path
            )

        self.save()

        print(
            "\nTable profiling complete."
        )


if __name__ == "__main__":

    TableProfiler().run()