"""
LetraCerta — Estudo Piloto
==========================

Script 01: Geração de dados sintéticos.

Por que dados sintéticos?
-------------------------
O estudo piloto prevê o risco de alfabetização inadequada no nível da escola.
Para isso, idealmente usaríamos os microdados reais do INEP (SAEB + Censo Escolar)
e do IBGE (INSE / PENSE). Como esses microdados são grandes, exigem cadastro
e têm licença própria, geramos aqui um conjunto sintético que REPRODUZ a
ESTRUTURA e as RELAÇÕES reais dos dados oficiais, para que:

  (1) o pipeline de modelagem rode de ponta a ponta;
  (2) as variáveis tenham nomes/semântica compatíveis com os microdados reais;
  (3) a troca pelos dados reais seja uma questão de ler outro arquivo
      (mesmas colunas, mesmo join por CO_ESCOLA).

O dataset gerado tem um "ground truth" conhecido, o que nos permite VALIDAR
o modelo: sabemos quais variáveis realmente importam e podemos conferir se
o modelo as recupera (sanity check do estudo piloto).

Estrutura de uma linha (uma escola):
-------------------------------------
  CO_ESCOLA            : código único da escola (chave de join)
  CO_UF                : código da unidade federativa
  TP_DEPENDENCIA       : 1 federal, 2 estadual, 3 municipal, 4 privada
  TP_LOCALIZACAO       : 1 urbana, 2 rural
  INSE_NIVEL           : nível socioeconômico (1 a 8, INSE/INEP)
  NU_MATRICULAS_2ANO   : número de matrículas no 2º ano (proxy de tamanho)
  NU_TURMAS_2ANO       : número de turmas no 2º ano
  MEDIA_ALUNOS_TURMA   : tamanho médio da turma
  P_POS_GRADUACAO      : % de docentes com pós-graduação (proxy formação)
  P_DOCENTES_EFETIVOS  : % de docentes com vínculo efetivo (proxy estabilidade)
  TEM_INTERNET         : 1 se a escola tem acesso à internet
  TEM_BIBLIOTECA       : 1 se a escola tem biblioteca/sala de leitura
  P_ALUNOS_TEMPO_INTEGRAL : % de alunos em tempo integral
  PROFICIENCIA_LP_MEDIA : média da proficiência em Língua Portuguesa (SAEB)
  PROFICIENCIA_LP_DP   : desvio-padrão da proficiência
  N_ALUNOS_AVALIADOS   : nº de alunos avaliados no SAEB
  P_ABAIXO_ADEQUADO    : % de alunos abaixo do nível "adequado"  (ALVO)
  RISCO_ALFABETIZACAO  : alvo binário = 1 se P_ABAIXO_ADEQUADO >= 30%

Mecanismo gerador (ground truth):
---------------------------------
A proficiência média é determinada, em ordem de importância, por:
  INSE_NIVEL          (forte, positivo)
  P_POS_GRADUACAO     (moderado, positivo)
  MEDIA_ALUNOS_TURMA  (fraco, negativo)
  TEM_BIBLIOTECA      (fraco, positivo)
  TEM_INTERNET        (fraco, positivo)
  + ruído regional (CO_UF) e ruído aleatório.

Assim, o modelo ideal DEVE dar maior importância a INSE e formação docente —
algo que verificamos no Script 02 via feature importance.
"""

import math

import numpy as np
import pandas as pd


def _norm_cdf(x):
    """CDF da normal padrão (implementação manual para evitar dependência de scipy)."""
    return np.vectorize(lambda v: 0.5 * (1 + math.erf(v / math.sqrt(2))))(x)


# ----------------------------------------------------------------------
# Semente fixa para reprodutibilidade
# ----------------------------------------------------------------------
rng = np.random.default_rng(42)

# ----------------------------------------------------------------------
# Parâmetros da simulação
# ----------------------------------------------------------------------
N_ESCOLAS = 3000  # número de escolas simuladas

# Estados (CO_UF) com efeito regional no desempenho
UFS = [
    11, 12, 13, 14, 15, 16, 17,   # Norte
    21, 22, 23, 24, 25, 26, 27, 28, 29,  # Nordeste
    31, 32, 33, 35,                 # Sudeste
    41, 42, 43,                     # Sul
    50, 51, 52, 53,                 # Centro-Oeste
]
# efeito regional (menor no Norte/Nordeste, maior no Sul/Sudeste) — em pontos SAEB
efeito_uf = {uf: 0.0 for uf in UFS}
for uf in UFS:
    if 11 <= uf <= 17:   efeito_uf[uf] = -8.0   # Norte
    elif 21 <= uf <= 29: efeito_uf[uf] = -4.0   # Nordeste
    elif 31 <= uf <= 35: efeito_uf[uf] = +3.0   # Sudeste
    elif 41 <= uf <= 43: efeito_uf[uf] = +4.0   # Sul
    else:                efeito_uf[uf] = +0.0   # Centro-Oeste

# ----------------------------------------------------------------------
# Geração das covariáveis
# ----------------------------------------------------------------------
co_uf = rng.choice(UFS, size=N_ESCOLAS, p=[1/len(UFS)] * len(UFS))

# Dependência administrativa com viés regional simples
tp_dependencia = np.where(
    co_uf >= 41, rng.choice([1, 2, 3, 4], size=N_ESCOLAS, p=[0.02, 0.35, 0.45, 0.18]),
    rng.choice([1, 2, 3, 4], size=N_ESCOLAS, p=[0.01, 0.25, 0.60, 0.14])
)

tp_localizacao = rng.choice([1, 2], size=N_ESCOLAS, p=[0.80, 0.20])

# Nível socioeconômico: 1 (muito baixo) a 8 (muito alto)
# distribuição enviesada para a esquerda (maioria nas faixas intermediárias)
inse_nivel = np.clip(
    np.round(rng.normal(loc=4.2, scale=1.6, size=N_ESCOLAS)), 1, 8
).astype(int)

# Matrículas e turmas no 2º ano
nu_matriculas_2ano = np.clip(
    rng.lognormal(mean=4.2, sigma=0.9, size=N_ESCOLAS), 5, 800
).astype(int)
nu_turmas_2ano = np.clip(
    np.ceil(nu_matriculas_2ano / rng.uniform(18, 35, size=N_ESCOLAS)), 1, 60
).astype(int)
media_alunos_turma = nu_matriculas_2ano / nu_turmas_2ano

# Formação docente e estabilidade (correlacionados com INSE e dependência)
p_pos_graduacao = np.clip(
    25 + 6 * (inse_nivel - 4) + rng.normal(0, 12, N_ESCOLAS), 0, 100
)
p_docentes_efetivos = np.clip(
    55 + rng.normal(0, 18, N_ESCOLAS), 0, 100
)

# Infraestrutura (correlacionada com INSE e localização)
tem_internet = (rng.uniform(0, 1, N_ESCOLAS) < np.clip(0.55 + 0.05 * inse_nivel - 0.15 * (tp_localizacao == 2), 0, 1)).astype(int)
tem_biblioteca = (rng.uniform(0, 1, N_ESCOLAS) < np.clip(0.40 + 0.05 * inse_nivel - 0.10 * (tp_localizacao == 2), 0, 1)).astype(int)

p_alunos_tempo_integral = np.clip(
    rng.normal(10, 8, N_ESCOLAS), 0, 100
)

# ----------------------------------------------------------------------
# Geração do ALVO: proficiência média em Língua Portuguesa
# ----------------------------------------------------------------------
proficiencia_lp_media = (
    213.0                                     # intercepto (escala SAEB ~150-250)
    + 6.0 * (inse_nivel - 4.5)                # INSE: efeito dominante
    + 0.28 * (p_pos_graduacao - 50)           # formação docente
    - 0.55 * (media_alunos_turma - 28)        # tamanho da turma
    + 4.0 * tem_biblioteca                    # biblioteca
    + 3.0 * tem_internet                      # internet
    + 2.0 * (tp_localizacao == 1)             # urbana
    + np.array([efeito_uf[u] for u in co_uf]) # efeito regional
    + rng.normal(0, 7, N_ESCOLAS)             # ruído
)

proficiencia_lp_dp = 25 + rng.normal(0, 3, N_ESCOLAS)
n_alunos_avaliados = np.clip(
    (nu_matriculas_2ano * rng.uniform(0.7, 1.0, N_ESCOLAS)).astype(int), 1, None
)

# Percentual abaixo do nível "adequado" (ponto de corte ~200 na escala SAEB).
# A distância da média até o corte, em unidades de DP, dá a fração de alunos
# abaixo do corte (via CDF da normal). Adicionamos ruído de observação.
z = (200.0 - proficiencia_lp_media) / proficiencia_lp_dp
p_abaixo_adequado = np.clip(100 * _norm_cdf(z) + rng.normal(0, 2.5, N_ESCOLAS), 0, 100)

# Alvo binário: risco de alfabetização inadequada (>= 30% abaixo do adequado)
risco_alfabetizacao = (p_abaixo_adequado >= 30).astype(int)

# ----------------------------------------------------------------------
# Montagem do DataFrame
# ----------------------------------------------------------------------
df = pd.DataFrame({
    "CO_ESCOLA": np.arange(100000, 100000 + N_ESCOLAS),
    "CO_UF": co_uf,
    "TP_DEPENDENCIA": tp_dependencia,
    "TP_LOCALIZACAO": tp_localizacao,
    "INSE_NIVEL": inse_nivel,
    "NU_MATRICULAS_2ANO": nu_matriculas_2ano,
    "NU_TURMAS_2ANO": nu_turmas_2ano,
    "MEDIA_ALUNOS_TURMA": np.round(media_alunos_turma, 2),
    "P_POS_GRADUACAO": np.round(p_pos_graduacao, 2),
    "P_DOCENTES_EFETIVOS": np.round(p_docentes_efetivos, 2),
    "TEM_INTERNET": tem_internet,
    "TEM_BIBLIOTECA": tem_biblioteca,
    "P_ALUNOS_TEMPO_INTEGRAL": np.round(p_alunos_tempo_integral, 2),
    "PROFICIENCIA_LP_MEDIA": np.round(proficiencia_lp_media, 2),
    "PROFICIENCIA_LP_DP": np.round(proficiencia_lp_dp, 2),
    "N_ALUNOS_AVALIADOS": n_alunos_avaliados,
    "P_ABAIXO_ADEQUADO": np.round(p_abaixo_adequado, 2),
    "RISCO_ALFABETIZACAO": risco_alfabetizacao,
})

# ----------------------------------------------------------------------
# Gravação
# ----------------------------------------------------------------------
out_path = "dados/escolas_sinteticas.csv"
df.to_csv(out_path, index=False)
print(f"Dataset salvo em: {out_path}")
print(f"Dimensões: {df.shape}")
print(f"\nPrevalência do alvo (RISCO_ALFABETIZACAO = 1): {df['RISCO_ALFABETIZACAO'].mean():.1%}")
print("\nResumo das variáveis:")
print(df[["INSE_NIVEL", "P_POS_GRADUACAO", "MEDIA_ALUNOS_TURMA",
          "PROFICIENCIA_LP_MEDIA", "P_ABAIXO_ADEQUADO"]].describe().round(2).to_string())
