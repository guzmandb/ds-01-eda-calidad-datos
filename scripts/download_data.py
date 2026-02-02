from __future__ import annotations

from pathlib import Path
from urllib.error import URLError, HTTPError
from urllib.request import urlretrieve
import sys

URLS = {
    "adult.data": "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data",
    "adult.test": "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.test",
}


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    raw_dir = repo_root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for name, url in URLS.items():
        target = raw_dir / name
        if target.exists():
            print(f"Ya existe: {target}")
            continue
        try:
            print(f"Descargando {name}...")
            urlretrieve(url, target)
        except (URLError, HTTPError) as exc:
            print("No se pudo descargar el archivo.")
            print("Verifica conexión a internet y disponibilidad de la fuente.")
            print(f"Detalle: {exc}")
            sys.exit(1)

    print("Listo. Verificar archivos en:", raw_dir)


if __name__ == "__main__":
    main()
