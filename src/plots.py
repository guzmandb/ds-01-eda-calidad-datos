from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def save_missingness_bar(missing_df: pd.DataFrame, output_path: Path) -> None:
    _ensure_parent(output_path)
    fig, ax = plt.subplots()
    ax.bar(missing_df["column"], missing_df["missing_rate"])
    ax.set_ylabel("Tasa de faltantes")
    ax.set_title("Missingness por columna")
    ax.tick_params(axis="x", rotation=90)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def save_numeric_hist(series: pd.Series, output_path: Path, title: str) -> None:
    _ensure_parent(output_path)
    fig, ax = plt.subplots()
    ax.hist(series.dropna(), bins=30)
    ax.set_title(title)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def save_boxplot(series: pd.Series, output_path: Path, title: str) -> None:
    _ensure_parent(output_path)
    fig, ax = plt.subplots()
    ax.boxplot(series.dropna(), vert=True)
    ax.set_title(title)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
