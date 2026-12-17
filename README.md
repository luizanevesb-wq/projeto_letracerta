# LetraCerta

Previsão de risco de alfabetização infantil a partir de dados contextuais e de rotina escolar.

Projeto Integrador — Especialização em Ciência de Dados (UTFPR).

## Visão geral

O LetraCerta estima o risco de alfabetização inadequada no nível da escola a partir de dados contextuais — nível socioeconômico (INSE), formação docente, infraestrutura e tamanho de turma — apoiando a tomada de decisão educacional de secretarias de educação, gestores e professores.

## Estudo piloto

O estudo piloto utiliza um conjunto de dados sintéticos que reproduz a estrutura dos microdados oficiais do INEP (SAEB e Censo Escolar). Compara dois modelos preditivos de risco:

| Modelo | AUC-ROC | F1 |
|---|---|---|
| Regressão Logística | 0,929 | 0,851 |
| Gradient Boosting | 0,917 | 0,841 |

## Estrutura

```
.
├── dados/          # escolas_sinteticas.csv (3000 escolas, 18 variáveis)
├── scripts/        # pipeline: geração de dados, modelagem e relatório
│   ├── 01_gerar_dados.py
│   ├── 02_modelagem.py
│   └── 03_gerar_docx.py
└── resultados/     # métricas e gráficos do piloto
```

## Como reproduzir

```bash
python3 scripts/01_gerar_dados.py
python3 scripts/02_modelagem.py
```

## Dependências

Python 3, com `pandas`, `numpy`, `scikit-learn` e `matplotlib`.

## Referências

- INEP. **Microdados do Sistema de Avaliação da Educação Básica (Saeb)**. Brasília: Inep, 2023.
- INEP. **Microdados do Censo Escolar da Educação Básica**. Brasília: Inep, 2025.
- INEP. **Nível Socioeconômico (Inse)**. Brasília: Inep.
