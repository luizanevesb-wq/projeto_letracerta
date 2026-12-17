"""
LetraCerta — Estudo Piloto
==========================

Script 02: Pipeline de modelagem e avaliação.

Fluxo:
  1. Leitura dos dados sintéticos
  2. Análise exploratória (EDA) resumida
  3. Pré-processamento (codificação de categóricas, normalização)
  4. Baseline (Regressão Logística) vs. Gradient Boosting
  5. Validação cruzada estratificada (5-fold) + métricas
  6. Importância de features (sanity check: recupera INSE e formação docente?)
  7. Gráficos salvos em resultados/

Métricas:
  - AUC-ROC  (discriminação)
  - Precisão (accuracy), recall, F1, precisão balanceada
  - Matriz de confusão no fold agregado

Por que essas métricas? O alvo é binário e moderadamente desbalanceado,
então accuracy sozinha engana: focamos em AUC e F1.
"""

import warnings

import matplotlib
matplotlib.use("Agg")  # backend sem interface gráfica
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore")

# ----------------------------------------------------------------------
# 1. Leitura
# ----------------------------------------------------------------------
df = pd.read_csv("dados/escolas_sinteticas.csv")
print(f"Dataset: {df.shape}")
print(f"Prevalência do alvo: {df['RISCO_ALFABETIZACAO'].mean():.1%}\n")

# ----------------------------------------------------------------------
# Definição de features e alvo
# ----------------------------------------------------------------------
ALVO = "RISCO_ALFABETIZACAO"

# Features categóricas (one-hot) e numéricas (escala)
CATEGORICAS = ["CO_UF", "TP_DEPENDENCIA", "TP_LOCALIZACAO"]
NUMERICAS = [
    "INSE_NIVEL",
    "MEDIA_ALUNOS_TURMA",
    "P_POS_GRADUACAO",
    "P_DOCENTES_EFETIVOS",
    "TEM_INTERNET",
    "TEM_BIBLIOTECA",
    "P_ALUNOS_TEMPO_INTEGRAL",
]

# Colunas que NÃO podem entrar (são o alvo ou vazam informação do alvo):
#  - RISCO_ALFABETIZACAO (alvo)
#  - P_ABAIXO_ADEQUADO, PROFICIENCIA_LP_MEDIA, PROFICIENCIA_LP_DP
#    (são a definição do alvo; usá-las = data leakage)
#  - CO_ESCOLA, NU_MATRICULAS_2ANO, NU_TURMAS_2ANO, N_ALUNOS_AVALIADOS
#    (identificadores / não preditivos no nível de escola)
EXCLUIDAS = [
    ALVO, "CO_ESCOLA", "P_ABAIXO_ADEQUADO",
    "PROFICIENCIA_LP_MEDIA", "PROFICIENCIA_LP_DP",
    "NU_MATRICULAS_2ANO", "NU_TURMAS_2ANO", "N_ALUNOS_AVALIADOS",
]

FEATURES = CATEGORICAS + NUMERICAS
X = df[FEATURES]
y = df[ALVO]

# ----------------------------------------------------------------------
# 2. EDA resumida
# ----------------------------------------------------------------------
print("=== EDA: correlação das numéricas com o alvo ===")
corr = df[NUMERICAS + [ALVO]].corr()[ALVO].drop(ALVO).sort_values(key=abs, ascending=False)
print(corr.round(3).to_string())
print()

# ----------------------------------------------------------------------
# 3. Pré-processamento
# ----------------------------------------------------------------------
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), NUMERICAS),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAS),
    ]
)

# ----------------------------------------------------------------------
# 4. Modelos
# ----------------------------------------------------------------------
modelos = {
    "Regressão Logística (baseline)": LogisticRegression(max_iter=2000, random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=300, learning_rate=0.05, max_depth=3,
        random_state=42,
    ),
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

print("=== Resultados (validação cruzada 5-fold, out-of-fold) ===\n")
resultados = {}
for nome, modelo in modelos.items():
    pipe = Pipeline([("pre", preprocessor), ("modelo", modelo)])
    y_prob = cross_val_predict(
        pipe, X, y, cv=cv, method="predict_proba"
    )[:, 1]
    y_pred = cross_val_predict(pipe, X, y, cv=cv, method="predict")

    auc = roc_auc_score(y, y_prob)
    acc = accuracy_score(y, y_pred)
    bacc = balanced_accuracy_score(y, y_pred)
    prec = precision_score(y, y_pred)
    rec = recall_score(y, y_pred)
    f1 = f1_score(y, y_pred)

    resultados[nome] = {
        "AUC-ROC": auc, "Accuracy": acc, "Balanced Acc": bacc,
        "Precision": prec, "Recall": rec, "F1": f1,
        "y_prob": y_prob, "y_pred": y_pred,
    }

    print(f"--- {nome} ---")
    print(f"  AUC-ROC      : {auc:.3f}")
    print(f"  Accuracy     : {acc:.3f}")
    print(f"  Balanced Acc : {bacc:.3f}")
    print(f"  Precision    : {prec:.3f}")
    print(f"  Recall       : {rec:.3f}")
    print(f"  F1           : {f1:.3f}")
    print()

# ----------------------------------------------------------------------
# 5. Tabela comparativa
# ----------------------------------------------------------------------
tabela = pd.DataFrame(
    {k: {m: v[m] for m in ["AUC-ROC", "Accuracy", "Balanced Acc", "Precision", "Recall", "F1"]}
     for k, v in resultados.items()}
).T
tabela.to_csv("resultados/metricas_modelos.csv")
print("=== Tabela comparativa (salva em resultados/metricas_modelos.csv) ===")
print(tabela.round(3).to_string())
print()

# ----------------------------------------------------------------------
# 6. Matriz de confusão (melhor modelo = Gradient Boosting)
# ----------------------------------------------------------------------
melhor = "Gradient Boosting"
cm = confusion_matrix(y, resultados[melhor]["y_pred"])
print(f"=== Matriz de confusão — {melhor} (out-of-fold) ===")
print(pd.DataFrame(cm, index=["Real 0", "Real 1"], columns=["Pred 0", "Pred 1"]).to_string())
print()

# ----------------------------------------------------------------------
# 7. Importância de features (sanity check do ground truth)
# ----------------------------------------------------------------------
gb = Pipeline([("pre", preprocessor), ("modelo", modelos["Gradient Boosting"])])
gb.fit(X, y)

# nomes das features após one-hot
cat_names = gb.named_steps["pre"].named_transformers_["cat"].get_feature_names_out(CATEGORICAS)
feature_names = list(NUMERICAS) + list(cat_names)
importancias = gb.named_steps["modelo"].feature_importances_

# Agrega a importância das one-hot de volta à variável original:
# as colunas geradas pelo OneHotEncoder têm o formato "<variavel>_<valor>".
imp_por_var = {v: 0.0 for v in NUMERICAS + CATEGORICAS}
for name, imp in zip(feature_names, importancias):
    if name in NUMERICAS:
        imp_por_var[name] = imp
    else:
        for v in CATEGORICAS:
            if name.startswith(v + "_"):
                imp_por_var[v] += imp
                break

imp_series = pd.Series(imp_por_var).sort_values(ascending=False)
print("=== Importância de features (Gradient Boosting) ===")
print(imp_series.round(4).to_string())
print()

# ----------------------------------------------------------------------
# 8. Gráficos
# ----------------------------------------------------------------------
# (a) Curva ROC comparando os dois modelos
fig, ax = plt.subplots(figsize=(6, 5))
for nome in ["Regressão Logística (baseline)", "Gradient Boosting"]:
    fpr, tpr, _ = roc_curve(y, resultados[nome]["y_prob"])
    auc = resultados[nome]["AUC-ROC"]
    ax.plot(fpr, tpr, label=f"{nome} (AUC={auc:.3f})")
ax.plot([0, 1], [0, 1], "k--", alpha=0.4)
ax.set_xlabel("Taxa de falsos positivos")
ax.set_ylabel("Taxa de verdadeiros positivos")
ax.set_title("Curva ROC — previsão de risco de alfabetização")
ax.legend(loc="lower right")
plt.tight_layout()
plt.savefig("resultados/roc_curva.png", dpi=150)
plt.close()

# (b) Importância de features
fig, ax = plt.subplots(figsize=(7, 5))
imp_series.plot(kind="barh", ax=ax)
ax.set_xlabel("Importância relativa")
ax.set_title("Importância das variáveis (Gradient Boosting)")
ax.invert_yaxis()
plt.tight_layout()
plt.savefig("resultados/feature_importance.png", dpi=150)
plt.close()

# (c) Distribuição do INSE por classe de risco
fig, ax = plt.subplots(figsize=(6, 4))
df.groupby(ALVO)["INSE_NIVEL"].plot(kind="kde", ax=ax, label=["Sem risco (0)", "Risco (1)"])
ax.set_xlabel("INSE (nível socioeconômico)")
ax.set_title("Distribuição do INSE por classe de risco")
ax.legend()
plt.tight_layout()
plt.savefig("resultados/inse_por_risco.png", dpi=150)
plt.close()

print("Gráficos salvos em resultados/: roc_curva.png, feature_importance.png, inse_por_risco.png")
print("\nPipeline concluído.")
