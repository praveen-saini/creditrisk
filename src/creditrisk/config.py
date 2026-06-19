"""
Central project configuration.

All paths used throughout the project should be defined here.
Never hardcode file paths anywhere else.
"""

from pathlib import Path

# =====================================================
# PROJECT ROOT
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# =====================================================
# DATA DIRECTORIES
# =====================================================

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw_datasets"

VISIT1_DIR = RAW_DATA_DIR / "visit1"
VISIT2_DIR = RAW_DATA_DIR / "visit2"

# -----------------------------------------------------
# INTERMEDIATE DATA
# -----------------------------------------------------

INTERIM_DIR = DATA_DIR / "interim"

INTERIM_VISIT1_DIR = (
    INTERIM_DIR / "visit1"
)

INTERIM_VISIT2_DIR = (
    INTERIM_DIR / "visit2"
)

# -----------------------------------------------------
# PROCESSED DATA
# -----------------------------------------------------

PROCESSED_DIR = DATA_DIR / "processed"

HOUSEHOLD_FEATURES_PATH = (
    PROCESSED_DIR / "household_features.parquet"
)

# -----------------------------------------------------
# ANALYTICS OUTPUTS
# -----------------------------------------------------

ANALYTICS_DIR = DATA_DIR / "analytics"

# =====================================================
# METADATA
# =====================================================

METADATA_DIR = PROJECT_ROOT / "metadata"

DATASET_CATALOG_PATH = (
    METADATA_DIR / "dataset_catalog.csv"
)

DATA_DICTIONARY_PATH = (
    METADATA_DIR / "data_dictionary.csv"
)

COLUMN_DICTIONARY_PATH = (
    METADATA_DIR / "column_dictionary.csv"
)

VALUE_DICTIONARY_PATH = (
    METADATA_DIR / "value_dictionary.csv"
)

COLUMN_LABELSET_MAPPING_PATH = (
    METADATA_DIR / "column_labelset_mapping.csv"
)

VARIABLE_VALUE_DICTIONARY_PATH = (
    METADATA_DIR / "variable_value_dictionary.csv"
)

TABLE_PROFILE_PATH = (
    METADATA_DIR / "table_profile.csv"
)

# =====================================================
# MANUAL OVERRIDES
# =====================================================

MAPPINGS_DIR = PROJECT_ROOT / "mappings"

MANUAL_COLUMN_OVERRIDES_PATH = (
    MAPPINGS_DIR / "manual_column_overrides.csv"
)

MANUAL_VALUE_OVERRIDES_PATH = (
    MAPPINGS_DIR / "manual_value_overrides.csv"
)

# =====================================================
# MASTER DATASETS
# =====================================================

MASTER_DATASET_PATH = (
    PROCESSED_DIR / "master_household.parquet"
)

FEATURE_DATASET_PATH = (
    PROCESSED_DIR / "master_features.parquet"
)

# =====================================================
# REPORTS
# =====================================================

REPORTS_DIR = PROJECT_ROOT / "reports"

VALIDATION_SUMMARY_PATH = (
    REPORTS_DIR / "validation_summary.csv"
)

COLUMN_QUALITY_PATH = (
    REPORTS_DIR / "column_quality.csv"
)

CLEANING_REPORT_PATH = (
    REPORTS_DIR / "cleaning_report.csv"
)

# =====================================================

TABLE_PROFILE_PATH = (
    METADATA_DIR / "table_profile.csv"
)

# =====================================================
# CLEANED DATA
# =====================================================

CLEANED_DIR = PROCESSED_DIR / "cleaned"

CLEANED_VISIT1_DIR = (
    CLEANED_DIR / "visit1"
)

CLEANED_VISIT2_DIR = (
    CLEANED_DIR / "visit2"
)

# =====================================================
# AGGREGATED DATA
# =====================================================

AGGREGATED_DIR = PROCESSED_DIR / "aggregated"

AGGREGATED_VISIT1_DIR = (
    AGGREGATED_DIR / "visit1"
)

AGGREGATED_VISIT2_DIR = (
    AGGREGATED_DIR / "visit2"
)

DEBT_FEATURES_PATH = (
    AGGREGATED_VISIT1_DIR / "debt_features.parquet"
)

LAND_FEATURES_PATH = (
    AGGREGATED_VISIT1_DIR / "land_features.parquet"
)

BUILDING_FEATURES_PATH = (
    AGGREGATED_VISIT1_DIR / "building_features.parquet"
)

TRANSPORT_ASSET_FEATURES_PATH = (
    AGGREGATED_VISIT1_DIR / "transport_asset_features.parquet"
)

# =====================================================
# DASHBOARD DATA
# =====================================================

DASHBOARD_DIR = (
    DATA_DIR / "dashboard"
)

STATE_DASHBOARD_PATH = (
    DASHBOARD_DIR / "state_dashboard.csv"
)

# =====================================================
# DASHBOARD VISUALS
# =====================================================

DASHBOARD_VISUALS_DIR = (
    DATA_DIR
    / "dashboard"
    / "visuals"
)

# =====================================================
# DIRECTORY CREATION
# =====================================================

DIRECTORIES = [

    DATA_DIR,

    RAW_DATA_DIR,
    VISIT1_DIR,
    VISIT2_DIR,

    INTERIM_DIR,
    INTERIM_VISIT1_DIR,
    INTERIM_VISIT2_DIR,

    PROCESSED_DIR,

    ANALYTICS_DIR,

    METADATA_DIR,

    MAPPINGS_DIR,

    REPORTS_DIR,

    CLEANED_DIR,
    CLEANED_VISIT1_DIR,
    CLEANED_VISIT2_DIR,

    AGGREGATED_DIR,
    AGGREGATED_VISIT1_DIR,
    AGGREGATED_VISIT2_DIR,

    DASHBOARD_DIR,

    DASHBOARD_VISUALS_DIR,
]

for directory in DIRECTORIES:

    directory.mkdir(
        parents=True,
        exist_ok=True
    )

