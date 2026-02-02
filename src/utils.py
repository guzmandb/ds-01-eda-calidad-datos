from __future__ import annotations

from pathlib import Path

import pandas as pd

ADULT_COLUMNS = [
    "age",
    "workclass",
    "fnlwgt",
    "education",
    "education_num",
    "marital_status",
    "occupation",
    "relationship",
    "race",
    "sex",
    "capital_gain",
    "capital_loss",
    "hours_per_week",
    "native_country",
    "income",
]

NUMERIC_COLUMNS = [
    "age",
    "fnlwgt",
    "education_num",
    "capital_gain",
    "capital_loss",
    "hours_per_week",
]

CATEGORICAL_COLUMNS = [
    "workclass",
    "education",
    "marital_status",
    "occupation",
    "relationship",
    "race",
    "sex",
    "native_country",
    "income",
]


def load_adult_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, names=ADULT_COLUMNS, na_values="?")


def missingness_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        pd.DataFrame({"missing_rate": df.isna().mean()})
        .reset_index(names="column")
        .sort_values("missing_rate", ascending=False)
    )


def uniqueness_table(df: pd.DataFrame) -> pd.DataFrame:
    return (
        pd.DataFrame({"n_unique": df.nunique(dropna=True)})
        .reset_index(names="column")
        .sort_values("n_unique", ascending=False)
    )


def outliers_iqr(df: pd.DataFrame, columns: list[str], factor: float = 1.5) -> pd.DataFrame:
    rows: list[dict[str, float]] = []
    for col in columns:
        series = df[col].dropna()
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - factor * iqr
        upper = q3 + factor * iqr
        outlier_count = int(((series < lower) | (series > upper)).sum())
        rows.append(
            {
                "column": col,
                "lower": float(lower),
                "upper": float(upper),
                "outliers": outlier_count,
            }
        )
    return pd.DataFrame(rows).sort_values("outliers", ascending=False)


def category_frequency(df: pd.DataFrame, column: str) -> pd.DataFrame:
    counts = df[column].value_counts(dropna=False)
    return counts.reset_index().rename(columns={"index": column, column: "count"})


def propose_validation_rules() -> pd.DataFrame:
    rules = [
        {
            "rule": "age between 16 and 90",
            "severity": "alta",
            "action": "rechazar",
            "rationale": "Rango plausible para edad laboral.",
        },
        {
            "rule": "hours_per_week between 1 and 99",
            "severity": "media",
            "action": "revisar",
            "rationale": "Valores extremos suelen ser errores de captura.",
        },
        {
            "rule": "education_num between 1 and 16",
            "severity": "media",
            "action": "revisar",
            "rationale": "Nivel educativo codificado en rango finito.",
        },
        {
            "rule": "capital_gain >= 0 and capital_loss >= 0",
            "severity": "alta",
            "action": "rechazar",
            "rationale": "Ganancias/pérdidas no negativas por definición.",
        },
        {
            "rule": "income in {<=50K, >50K}",
            "severity": "alta",
            "action": "rechazar",
            "rationale": "Etiqueta objetivo cerrada.",
        },
    ]
    return pd.DataFrame(rules)
