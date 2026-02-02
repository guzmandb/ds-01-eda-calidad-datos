
# EDA y Calidad de Datos — Adult Income (UCI)


## Contexto y problema
Antes de construir modelos, se requiere diagnosticar la calidad del dataset y documentar riesgos que puedan sesgar conclusiones. Este repo trabaja con un dataset tabular clásico de ingresos y variables demográficas, con el fin de identificar problemas de completitud, consistencia y posibles sesgos.

Análisis **reproducible** de calidad de datos para el dataset **Adult Income** del repositorio UCI: completitud (faltantes reales y semánticos), unicidad, consistencia de tipos, outliers (IQR) y reglas de validación propuestas.

## Objetivo medible
Entregar un reporte de calidad que incluya:
- métricas de faltantes y unicidad por variable,
- reglas de validación propuestas,
- lista priorizada de riesgos de calidad.

## Nivel
Fundamental.

## Habilidades demostradas
- EDA sistemático y diagnóstico de calidad.
- Definición de reglas de validación.
- Comunicación técnica de riesgos.

## Dataset
- Fuente: UCI Machine Learning Repository, Adult Income.
- Licencia: según la fuente oficial.
- Obtención: ver `data/README.md` o usar `python -m scripts.download_data`.

> Este repo **no versiona** el dataset por defecto. Se descarga con un script y se almacena en `data/raw/`.

---

## Estructura

```text
ds-01-eda-calidad-datos/
├── data/
│   └── raw/                  # dataset (no versionado)
├── notebooks/                # análisis (EDA)
├── reports/
│   ├── figures/              # figuras generadas (png)
│   └── report.md             # reporte final
├── docs/
│   ├── SETUP.md              # setup + troubleshooting
│   └── DATA.md               # política de datos
├── scripts/
│   └── download_adult_dataset.py
├── src/
│   ├── utils.py
│   └── plots.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Quickstart (Windows)

### 1) Entorno e instalación

```bash
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -U pip
pip install -r requirements.txt
```

> Si PowerShell bloquea `activate`, usa CMD:  
> `.\.venv\Scripts\activate.bat`

### 2) Descargar dataset

```bash
python scripts/download_adult_dataset.py
```

Esto crea:
- `data/raw/adult.data`
- `data/raw/adult.test`
- `data/raw/adult.names`

### 3) Ejecutar notebooks

```bash
jupyter lab
```

Ejecuta el notebook principal en `notebooks/`.  
Se generan figuras en `reports/figures/`.

---

## Resultados (estado actual)

- `df.shape = (48843, 15)`
- Missing real (NaN) ~ 0.002% en varias columnas (≈ 1 fila anómala)
- Missing semántico `"?"` en `workclass`: **2799** registros (**5.73%**)
- Outliers IQR (interpretación: rareza ≠ error):
  - `hours_per_week`: 13496 (27.63%)
  - `capital_gain`: 4035 (8.26%)
  - `capital_loss`: 2282 (4.67%)

➡️ Ver detalle en: **`reports/report.md`**.

## Metodología
1. Ingesta reproducible y normalización de tipos.
2. Perfilado de completitud, rangos y categorías esperadas.
3. Detección de outliers con criterios robustos.
4. Análisis por segmentos para identificar sesgos de muestreo.
5. Propuesta de reglas de validación y criterios de aceptación.

## Decisiones técnicas
- No se imputa en la fase de diagnóstico para no ocultar el problema.
- Se priorizan reglas legibles y trazables sobre heurísticas opacas.
- Se analizan variables sensibles de forma agregada para evitar conclusiones individuales.

## Evaluación y validación
- Comparación de distribuciones con referencias internas.
- Revisión manual de outliers extremos.
- Validación cruzada de reglas con un subconjunto independiente.

## Riesgos y limitaciones
- Posibles sesgos de muestreo que distorsionen frecuencias.
- Ausencia de validación contra fuentes externas.
- No se evalúa drift temporal.

---

## Licencia

Ver `LICENSE`.