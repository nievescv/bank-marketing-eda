# Bank Marketing — EDA, sesgo y feature engineering

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-yellow?style=flat-square)](LICENSE)
[![Dataset CC BY 4.0](https://img.shields.io/badge/Dataset-CC%20BY%204.0-lightgrey?style=flat-square)](https://creativecommons.org/licenses/by/4.0/)

> ¿Están estos datos listos para entrenar un modelo fiable?

Un caso de estudio reproducible sobre el dataset **Bank Marketing** de UCI: 41.188 contactos de una campaña de telemarketing, 21 columnas y una tasa de éxito del **11,27 %**. El objetivo no es solo entrenar un modelo, sino decidir qué datos merecen entrar en él: detectar fugas, hacer explícitas las ausencias, medir sesgo y comprobar si la ingeniería de características aporta algo real.

> **English summary:** A reproducible EDA and feature-engineering case study on the UCI Bank Marketing dataset. It covers target leakage in `duration`, hidden missing values, bias by marital status and age, and a scikit-learn pipeline. Without the leaky feature, the model reaches **AUC 0.805**; including it inflates the score to **0.943**.

**[Abrir el notebook ejecutado →](notebook/bank_marketing_eda.ipynb)**

## El dataset

| Campo | Valor |
|---|---|
| Fuente | [UCI Machine Learning Repository, id 222](https://archive.ics.uci.edu/dataset/222/bank+marketing) |
| Fichero | `bank-additional-full.csv` |
| Filas | 41.188 |
| Columnas | 21 (20 predictoras + `y`) |
| Target | `y`: ¿contrata el depósito? |
| Positivos | 4.640 (**11,27 %**) |
| Duplicados exactos | 12 |
| Periodo | 2008–2010 |
| Licencia | CC BY 4.0 |

Cita: S. Moro, P. Cortez y P. Rita. *A Data-Driven Approach to Predict the Success of Bank Telemarketing*. Decision Support Systems, 62:22–31, 2014.

## Qué hice

- **EDA:** distribuciones, correlaciones, desbalance del target y calidad de los datos.
- **Ausencias encubiertas:** el dataset no tiene `NaN`, pero sí **52.391 ausencias encubiertas**: 12.718 `unknown` en variables categóricas y 39.673 valores `pdays = 999` (nunca contactado). Se hacen explícitas y se imputan dentro del pipeline.
- **Auditoría de fuga:** `duration` (duración de la llamada) solo se conoce después de la llamada. Se excluye del modelo realista.
- **Sesgo:** se miden tasas de éxito por estado civil y grupo de edad, con intervalos de confianza, *demographic parity* y divergencia de Jensen-Shannon.
- **Ingeniería de características:** se crean `education_anios`, `contactado_antes`, `campaign_log` e `intensidad_contacto`.
- **Modelo:** `LogisticRegression` con `class_weight="balanced"`, `StandardScaler` + `OneHotEncoder` dentro de un `Pipeline`, split estratificado 75/25 y semilla 42.

## Resultados

| Modelo | AUC | PR-AUC |
|:--|--:|--:|
| A. Realista, sin `duration` | **0,805** | 0,465 |
| B. Con `duration` (fuga) | **0,943** | 0,610 |
| C. Realista + ingeniería de características | **0,806** | 0,461 |

- **La fuga importa:** incluir `duration` sube el AUC de 0,805 a 0,943. Es una mejora falsa: la variable no está disponible antes de decidir.
- **El sesgo está en los datos:** los solteros convierten un 14,0 % frente al 10,2 % de los casados (+3,8 pp); los mayores de 60, un 45,5 % frente al 9,4 % del grupo 30–44 (+36,1 pp). Es sesgo de los datos, no una prueba de discriminación del modelo.
- **La ingeniería de características no mejora el AUC de forma material** (+0,001). Su valor está en la trazabilidad y en dejar el dataset más limpio, no en rascar décimas.
- **Sin `duration`,** el modelo realista obtiene AUC 0,805 y PR-AUC 0,465; es una base honesta para seguir iterando.

## Figuras

### Desbalance del target

![Distribución del target](figures/fig01_target.png)

### Ausencias encubiertas

![Ausencias encubiertas](figures/fig02_nulos_encubiertos.png)

### Sesgo por edad

![Tasa de éxito por grupo de edad](figures/fig06_bias_edad.png)

### Fuga de información

![AUC con y sin duration](figures/fig07_leakage_auc.png)

## Estructura

```text
bank-marketing-eda/
├── notebook/
│   └── bank_marketing_eda.ipynb
├── figures/                    # 10 figuras del análisis
├── src/
│   └── descarga_datos.py       # descarga el dataset de UCI
├── requirements.txt
├── LICENSE
└── README.md
```

## Reproducir

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python src/descarga_datos.py
jupyter lab notebook/bank_marketing_eda.ipynb
```

El notebook está ejecutado de arriba abajo y guarda las figuras en `figures/`. La descarga deja el CSV en `data/raw/`, que no se versiona.

## Limitaciones

- **Sin identificador de cliente:** no se puede deduplicar por persona ni garantizar independencia entre filas.
- **Datos de 2008–2010:** las variables macroeconómicas introducen riesgo de *drift* temporal.
- **Un único split:** la comparación de modelos es exploratoria, no una evaluación final.
- **12 duplicados exactos** en el dataset original.
- **Sesgo medido, no mitigado:** el análisis documenta las diferencias; no se aplica una técnica de mitigación.
- **`month` se mantiene con cautela:** puede mezclar estacionalidad con señal y favorecer el *drift*.

## Licencia

El código se distribuye bajo **MIT** (ver `LICENSE`). El dataset se mantiene bajo **CC BY 4.0**; conserva la atribución a Moro, Cortez y Rita (2014).

## Autora

**Nieves Casado Vicente** — ASIR · Big Data & IA · 2026/2027
