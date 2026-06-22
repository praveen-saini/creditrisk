import json

import pandas as pd

from pathlib import Path

from .mapping_resolver import (
    resolve_value
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT /
    "data" /
    "processed" /
    "master_household_v2.parquet"
)


def execute_plan(plan):

    if isinstance(
        plan,
        str
    ):
        plan = (
            plan
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        plan = json.loads(plan)

    df = pd.read_parquet(
        DATA_PATH
    )

    action = plan.get(
        "action"
    )

    if action == "metadata_lookup":

        return {
            "status": "metadata_lookup"
        }

    if action == "aggregation":

        return execute_aggregation(
            df,
            plan
        )

    if action == "ranking":

        return execute_ranking(
            df,
            plan
        )

    return {
        "error":
        "Unsupported action"
    }
def execute_aggregation(
    df,
    plan
):

    column = plan.get(
        "target_column"
    )

    aggregation = plan.get(
        "aggregation"
    )

    filters = plan.get(
        "filters",
        {}
    )

    filtered_df = df.copy()

    for key, value in filters.items():

        if key in filtered_df.columns:

            filtered_df = (
                filtered_df[
                    filtered_df[key]
                    == value
                ]
            )

        elif key == "state":

            state_code = (
                resolve_value(
                    "State",
                    value
                )
            )

            if state_code is not None:

                filtered_df = (
                    filtered_df[
                        filtered_df[
                            "state_code"
                        ].astype(float)
                        == float(state_code)
                    ]
                )

    if aggregation == "mean":

        result = (
            filtered_df[
                column
            ].mean()
        )

    elif aggregation == "sum":

        result = (
            filtered_df[
                column
            ].sum()
        )

    elif aggregation == "count":

        result = len(
            filtered_df
        )

    else:

        result = None

    return {
        "action":
        "aggregation",

        "column":
        column,

        "aggregation":
        aggregation,

        "value":
        result
    }
def execute_ranking(
    df,
    plan
):

    column = plan.get(
        "target_column"
    )

    group_by = plan.get(
        "group_by"
    )

    limit = plan.get(
        "limit",
        10
    )

    ranking = (
        df
        .groupby(group_by)[column]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(limit)
    )

    return (
        ranking
        .to_dict()
    )