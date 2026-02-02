# Reporte EDA y Calidad de Datos — Adult Income (UCI)

**Repositorio:** `ds-01-eda-calidad-datos`  
**Dataset:** Adult Income (UCI Machine Learning Repository)  
**Fecha:** 2026-02-02

---

## 1) Resumen ejecutivo

Se evaluó la calidad del dataset **Adult Income** con foco en **completitud**, **unicidad**, **consistencia de tipos**, **faltantes semánticos** (`"?"`) y **detección de outliers** (IQR).

**Tamaño final (train + test):** **48843 filas x 15 columnas**.

### Hallazgos clave
1. **Faltantes reales (NaN) casi nulos**: las columnas con mayor `missing_rate` están alrededor de **0.00002 (~0.002%)**, equivalente a ~**1 registro** sobre 48843.  
2. Existe **faltante semántico** codificado como `"?"` (no NaN).  
   - En `workclass` hay **2799 registros** con `"?"` (**5.73%**).  
3. Outliers por IQR:
   - `hours_per_week` produce muchos outliers alrededor del “standard week” (40h), lo que suele ser **plausible** (part-time / overtime).  
   - `capital_gain/loss` quedan con IQR=0 por concentración en 0 ⇒ cualquier no-cero aparece como outlier (normal en este dataset).

### Recomendación prioritaria
- Normalizar `"?"` y `" ?"` a `NaN` en la carga (`na_values=["?", " ?"]`, `skipinitialspace=True`).  
- Revisar `adult.test`: si contiene una primera fila no-data, usar `skiprows=1` (la evidencia de NaNs sugiere 1 registro anómalo).

---

## 2) Reproducibilidad

```bash
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -U pip
pip install -r requirements.txt
python scripts/download_adult_dataset.py
jupyter lab
```

---

## 3) Diagnóstico de calidad (resultados)

### 3.1 Completitud (Missingness real: NaN)
Top de columnas con missing_rate más alto (todas con ~0.00002):
- `workclass`, `fnlwgt`, `education`, `marital_status`, `education_num`,
  `occupation`, `relationship`, `capital_loss`, `race`, `sex`

**Interpretación:** patrón consistente con **≈ 1 fila anómala**, no con faltantes estructurales.

**Figura:** `reports/figures/missingness.png`  
![](figures/missingness.png)

---

### 3.2 Unicidad (Cardinalidad)
Top 10 (número de valores únicos):
1. `fnlwgt` → **28523**
2. `age` → **147**
3. `capital_gain` → **123**
4. `capital_loss` → **99**
5. `hours_per_week` → **96**
6. `native_country` → **42**
7. `education` → **16**
8. `education_num` → **16**
9. `occupation` → **15**
10. `workclass` → **9**

---

### 3.3 Outliers (IQR)
Detección por IQR (límites `Q1±1.5*IQR`):

| columna | lower | upper | outliers | % aprox |
|---|---:|---:|---:|---:|
| `hours_per_week` | 32.50 | 52.50 | 13496 | 27.63% |
| `capital_gain` | 0.00 | 0.00 | 4035 | 8.26% |
| `capital_loss` | 0.00 | 0.00 | 2282 | 4.67% |
| `education_num` | 4.50 | 16.50 | 1794 | 3.67% |
| `fnlwgt` | -62586.75 | 417779.25 | 1453 | 2.97% |
| `age` | -2.00 | 78.00 | 216 | 0.44% |

**Interpretación:** IQR funciona bien para detectar rarezas, pero en distribuciones con “masa” en 0 (`capital_gain/loss`) el criterio marca como outlier cualquier valor distinto de 0. Recomendación: combinar IQR con reglas de plausibilidad.

---

### 3.4 Consistencia categórica — `workclass`
Frecuencias principales:
- `Private`: 33906
- `Self-emp-not-inc`: 3862
- `Local-gov`: 3136
- `"?"`: 2799 (**5.73%**)
- `State-gov`: 1981
- `Self-emp-inc`: 1695
- `Federal-gov`: 1432
- `Without-pay`: 21
- `Never-worked`: 10
- `NaN`: 1

**Interpretación:** `"?"` representa faltante semántico y debe tratarse explícitamente en pipelines.

---

## 4) Reglas de validación propuestas (Quality Gates)

### 4.1 Parsing (hard rules)
1. `na_values=["?", " ?"]`
2. `skipinitialspace=True`
3. `adult.test`: aplicar `skiprows=1` si la primera fila no es observación
4. Coerción numérica: `to_numeric(errors="coerce")`

### 4.2 Rangos (hard/soft según política)
- `age`: 0–120  
- `hours_per_week`: 0–100 (o 1–99 según criterio)  
- `education_num`: 1–16  
- `capital_gain`, `capital_loss`: >= 0  

### 4.3 Categóricas
- trimming/normalización
- allowed-set + bucket “Other/Unknown”
- monitoreo del % de “Unknown”

---

## 5) Conclusiones

1. NaNs reales casi inexistentes; probable **1 fila** anómala del test.  
2. Principal issue: **faltantes semánticos** `"?"` (ej. `workclass` 5.73%).  
3. Outliers IQR deben interpretarse como **rareza**, no error: ajustar según objetivo (EDA vs ML).

---

## 6) Próximos pasos

1. Blindar `load_adult_csv` (na_values + skipinitialspace + skiprows)  
2. Automatizar quality gates (pytest)  
3. Definir política para `"?"` (imputación vs “Unknown” vs drop)  
