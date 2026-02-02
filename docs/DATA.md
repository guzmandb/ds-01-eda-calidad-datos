# Política de datos

Este repositorio **no versiona datasets** (por tamaño/licencia/buenas prácticas).  
Los datos se descargan y se almacenan localmente en:

- `data/raw/adult.data`
- `data/raw/adult.test`
- `data/raw/adult.names`

## Descarga

```bash
python scripts/download_adult_dataset.py
```

## Ignorar datos en Git
Verificar `.gitignore`:

```gitignore
data/**
!data/.gitkeep
```
