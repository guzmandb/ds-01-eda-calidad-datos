from __future__ import annotations

from pathlib import Path
import sys


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    raw_dir = repo_root / "data" / "raw"
    required = [raw_dir / "adult.data", raw_dir / "adult.test"]
    missing = [str(p) for p in required if not p.exists()]

    if missing:
        print("Faltan archivos requeridos en data/raw:")
        for item in missing:
            print(f"- {item}")
        print("Descarga los datos y reintenta. Ejemplo: python -m scripts.download_data")
        sys.exit(1)

    figures_dir = repo_root / "reports" / "figures"
    report_path = repo_root / "reports" / "report.md"
    figures_dir.mkdir(parents=True, exist_ok=True)

    print("Checklist de reporte")
    print("1) Ejecutar notebooks/01_principal.ipynb")
    print("2) Verificar figuras en:", figures_dir)
    print("3) Completar:", report_path)


if __name__ == "__main__":
    main()
