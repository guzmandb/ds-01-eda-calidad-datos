# Setup y Troubleshooting (Windows)

## 1) Crear entorno

```bash
python -m venv .venv
```

### PowerShell
```bash
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea scripts:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### CMD
```bat
.\.venv\Scripts\activate.bat
```

## 2) Instalar dependencias
```bash
python -m pip install -U pip
pip install -r requirements.txt
```

## 3) Kernel para VS Code (recomendado)
```bash
pip install ipykernel
python -m ipykernel install --user --name ds01-eda --display-name "Python (ds01-eda)"
```

En VS Code: seleccionar kernel **Python (ds01-eda)**.

## 4) Error: `ModuleNotFoundError: pandas`
Causa: el notebook se ejecuta con otro intérprete.  
Solución: seleccionar el intérprete `.venv` del repo o el kernel `ds01-eda`.

## 5) Ejecutar notebooks por CLI
```bash
jupyter nbconvert --execute --to notebook --inplace notebooks\*.ipynb
```
