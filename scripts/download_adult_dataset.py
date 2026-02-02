from __future__ import annotations
from pathlib import Path
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = REPO_ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

URL_BASE = "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/"
FILES = {
    "adult.data": URL_BASE + "adult.data",
    "adult.test": URL_BASE + "adult.test",
    "adult.names": URL_BASE + "adult.names",
}

def download(url: str, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"OK (ya existe): {dest.name}")
        return
    print(f"Descargando: {dest.name} ...")
    urllib.request.urlretrieve(url, dest)
    print(f"OK: {dest} ({dest.stat().st_size} bytes)")

def main() -> None:
    for name, url in FILES.items():
        download(url, RAW_DIR / name)

    # sanity check mínimo
    for req in ("adult.data", "adult.test"):
        p = RAW_DIR / req
        if not p.exists() or p.stat().st_size == 0:
            raise RuntimeError(f"Fallo descargando {req}")

    print("Dataset Adult listo en data/raw/")

if __name__ == "__main__":
    main()
