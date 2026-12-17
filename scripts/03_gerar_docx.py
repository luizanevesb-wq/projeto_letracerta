"""
LetraCerta — Geração do documento final (.docx)
================================================

Gera o documento do Projeto Integrador seguindo o template da UTFPR:
  Capa, 1. Visão Geral, 2. Épicos e Atributos de Qualidade,
  3. Histórias do Usuário e Critérios de Aceite,
  4. Priorização de Backlog do Produto,
  + 5. Estudo Piloto e 6. Trabalhos Relacionados (para cobrir a rubrica técnica).

O documento é salvo em docs/LetraCerta_Projeto_Integrador.docx
"""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

doc = Document()

# ----------------------------------------------------------------------
# Estilos básicos
# ----------------------------------------------------------------------
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)


def h1(text):
    p = doc.add_heading(text, level=1)
    return p


def h2(text):
    p = doc.add_heading(text, level=2)
    return p


def h3(text):
    p = doc.add_heading(text, level=3)
    return p


def para(text, bold=False, italic=False):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    return p


def bullet(text):
    return doc.add_paragraph(text, style="List Bullet")


# ----------------------------------------------------------------------
# CAPA
# ----------------------------------------------------------------------
for _ in range(3):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Universidade Tecnológica Federal do Paraná - Campus Dois Vizinhos")
r.bold = True
r.font.size = Pt(14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Especialização em Ciência de Dados")
r.font.size = Pt(12)

for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("LetraCerta")
r.bold = True
r.font.size = Pt(26)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Previsão de risco de alfabetização infantil a partir de dados "
               "contextuais e de rotina escolar")
r.italic = True
r.font.size = Pt(13)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Aplicando Engenharia de Software em Ciência de Dados")
r.font.size = Pt(12)

for _ in range(6):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Nome: Luiza Gante")

for _ in range(2):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("Dois Vizinhos - PR")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("2026")

doc.add_page_break()

# ----------------------------------------------------------------------
# 1. VISÃO GERAL
# ----------------------------------------------------------------------
h1("1. VISÃO GERAL")
para("Este projeto une Ciência de Dados e Engenharia de Software na construção de "
     "uma plataforma preditiva. O LetraCerta nasce da ideia de acompanhar o "
     "contexto escolar e a rotina das crianças para sinalizar, o quanto antes, quem "
     "está em risco de não se alfabetizar na idade esperada.")

h2("1.1. PROBLEMA")
para("Saber ler e escrever na idade certa é um dos maiores preditores de sucesso "
     "escolar. No Brasil, porém, muitas crianças terminam o 2º ano do Ensino "
     "Fundamental ainda longe do nível esperado de leitura e escrita. O ponto "
     "crítico é que, em geral, essa dificuldade só é percebida tarde demais — "
     "quando a defasagem já se instalou e, por isso, se tornou mais difícil e cara "
     "de reverter.")
para("Faltam instrumentos que cruzem, de forma automática e contínua, indicadores "
     "como nível socioeconômico, infraestrutura da escola, formação dos professores "
     "e tamanho das turmas para antecipar esse risco e direcionar ações pedagógicas "
     "antes que o problema se consolide.")

h2("1.2. POTENCIAIS USUÁRIOS")
bullet("Secretarias municipais/estaduais de Educação — para políticas públicas e "
       "alocação de recursos em escolas de maior risco.")
bullet("Gestores e diretores escolares — para monitorar a evolução de suas turmas "
       "e planejar intervenções.")
bullet("Professores alfabetizadores — para identificar alunos com risco e "
       "personalizar o acompanhamento.")
bullet("Famílias/responsáveis — para receber recomendações de rotina e leitura em "
       "casa.")
bullet("Pesquisadores em educação — para análise de fatores associados à "
       "alfabetização.")

h2("1.3. OBJETIVOS DO PROJETO")
para("Objetivo geral: desenvolver um sistema que estime o risco de alfabetização "
     "inadequada por escola — e, numa etapa futura, por criança — a partir de dados "
     "contextuais e de rotina, apoiando quem toma decisões na educação.", bold=True)
para("Objetivos específicos:")
bullet("Integrar dados de contexto escolar (Censo Escolar e INSE) e de desempenho "
       "(SAEB).")
bullet("Treinar e validar um modelo preditivo de risco por meio de um estudo "
       "piloto.")
bullet("Garantir que as previsões sejam explicáveis para quem atua na escola.")
bullet("Entregar um produto com histórias de usuário priorizadas por valor e "
       "esforço.")

doc.add_page_break()

# ----------------------------------------------------------------------
# 2. ÉPICOS E ATRIBUTOS DE QUALIDADE
# ----------------------------------------------------------------------
h1("2. ÉPICOS E ATRIBUTOS DE QUALIDADE")

h2("2.1. Épicos")
para("Épicos (EP):")
para("EP1: Gestão de cadastro e perfil da criança.", bold=True)
para("EP2: Coleta de indicadores de rotina (sono, tempo de tela, leitura em casa).", bold=True)
para("EP3: Registro de avaliações de leitura (fluência, consciência fonológica).", bold=True)
para("EP4: Motor de inteligência artificial de previsão de risco.", bold=True)
para("EP5: Dashboard e emissão de recomendações pedagógicas.", bold=True)

h2("2.2. Atributos de Qualidade")
para("Categoria: atributo de qualidade (requisito não funcional - RNF).")
para("RNF01 - Segurança/Privacidade: os dados tratados são de menores de idade "
     "e, portanto, sensíveis, devendo atender à LGPD (consentimento dos "
     "responsáveis, anonimização e controle de acesso).")
para("RNF02 - Usabilidade/Explicabilidade: as previsões do modelo devem ser "
     "interpretáveis para usuários não técnicos (professores e gestores), com "
     "explicação do porquê de cada risco apontado.")
para("RNF03 - Desempenho: o modelo deve gerar predições em lote para milhares de "
     "escolas em tempo aceitável (segundos a poucos minutos).")
para("RNF04 - Escalabilidade: a arquitetura deve suportar o crescimento do número "
     "de escolas e a inclusão de novas fontes de dados sem reescrita do núcleo.")

doc.add_page_break()

# ----------------------------------------------------------------------
# 3. HISTÓRIAS DO USUÁRIO E CRITÉRIOS DE ACEITE
# ----------------------------------------------------------------------
h1("3. HISTÓRIAS DO USUÁRIO E CRITÉRIOS DE ACEITE")

h2("3.1 Histórias do Usuário (HUs)")

h3("ÉPICO EP1: Gestão de cadastro e perfil da criança")
para("HU1: Como professor(a), quero cadastrar uma criança com seus dados básicos "
     "(idade, turma, escola) para iniciar o acompanhamento individualizado.")

h3("ÉPICO EP2: Coleta de indicadores de rotina")
para("HU2: Como responsável, quero registrar diariamente o sono, o tempo de tela e "
     "a prática de leitura em casa para alimentar a análise de rotina.")

h3("ÉPICO EP3: Registro de avaliações de leitura")
para("HU3: Como professor(a), quero registrar o resultado de avaliações de leitura "
     "(fluência e consciência fonológica) para acompanhar a evolução da criança.")

para("HU4: Como gestor(a), quero visualizar o histórico e a evolução das turmas "
     "por meio de gráficos e relatórios para apoiar decisões pedagógicas.")

h3("ÉPICO EP4: Motor de inteligência artificial")
para("HU5: Como gestor(a), quero que o sistema estime o risco de alfabetização "
     "inadequada de cada escola/criança para priorizar intervenções.")

para("HU6: Como professor(a), quero receber recomendações de atividades "
     "personalizadas conforme o perfil de risco de cada criança.")

para("HU7: Como pesquisador(a), quero que o sistema agrupe perfis semelhantes de "
     "risco (clusterização) para identificar padrões e fatores comuns.")

h3("ÉPICO EP5: Dashboard e recomendações")
para("HU8: Como diretor(a), quero receber alertas automáticos quando uma turma ou "
     "escola entrar em nível de risco elevado, para agir rapidamente.")

h2("3.2 Critérios de Aceite")

h3("ÉPICO EP2 — HU2 (registro de rotina)")
para("CRITÉRIO DE ACEITE 1", bold=True)
para("CENÁRIO 1:")
para("Dado que o responsável está autenticado no aplicativo")
para("Quando ele informa as horas de sono, o tempo de tela e se houve leitura em "
     "casa no dia")
para("Então o sistema valida os valores (sono entre 0 e 24h, tela não negativa) e "
     "grava o registro associado à criança e à data, exibindo confirmação.")

h3("ÉPICO EP4 — HU5 (previsão de risco)")
para("CRITÉRIO DE ACEITE 2", bold=True)
para("CENÁRIO 1:")
para("Dado que existe um conjunto de escolas com dados de contexto carregados")
para("Quando o usuário solicita a previsão de risco")
para("Então o sistema retorna, para cada escola, o risco estimado (baixo/médio/"
     "alto) com uma medida de confiança e a lista dos principais fatores que "
     "contribuíram para aquele resultado.")

doc.add_page_break()

# ----------------------------------------------------------------------
# 4. PRIORIZAÇÃO DE BACKLOG DO PRODUTO
# ----------------------------------------------------------------------
h1("4. PRIORIZAÇÃO DE BACKLOG DO PRODUTO")

h2("Priorização do Backlog do Produto (Matriz Esforço x Valor)")
para("Valores de 0 a 10 para cada HU.")

table = doc.add_table(rows=1, cols=3)
table.style = "Light Grid Accent 1"
hdr = table.rows[0].cells
hdr[0].text = "HUs"
hdr[1].text = "Valor"
hdr[2].text = "Esforço"

dados_backlog = [
    ("HU01 – Cadastrar criança", "9", "3"),
    ("HU02 – Registrar rotina", "9", "4"),
    ("HU03 – Registrar avaliação", "8", "5"),
    ("HU04 – Ver histórico", "7", "3"),
    ("HU05 – Prever risco (IA)", "10", "8"),
    ("HU06 – Recomendar atividade (IA)", "9", "7"),
    ("HU07 – Agrupar perfis (IA)", "6", "6"),
    ("HU08 – Alerta automático (IA)", "9", "5"),
]
for hu, valor, esforco in dados_backlog:
    row = table.add_row().cells
    row[0].text = hu
    row[1].text = valor
    row[2].text = esforco

doc.add_paragraph()

h2("PRIORIDADE")
para("MÁXIMA: HU05, HU02", bold=True)
para("ALTA: HU01, HU06, HU08", bold=True)
para("MÉDIA: HU03, HU04", bold=True)
para("BAIXA: HU07", bold=True)

doc.add_paragraph()

h2("Backlog da Sprint")
para("A definição das sprints considerou prioridade, dependências técnicas, fluxo "
     "de uso e redução de riscos. O motor de IA (HU05) depende de haver dados "
     "cadastrados (HU01) e de rotina (HU02); por isso, embora seja a maior "
     "prioridade de valor, entra junto com os habilitadores de dados.")

h3("SPRINT 01")
para("HUs: HU01 (cadastro), HU02 (rotina), HU05 (previsão de risco — baseline).", bold=True)
para("JUSTIFICATIVA: começa pelos habilitadores de dados (cadastro e rotina), sem "
     "os quais nenhuma funcionalidade de IA funciona. Entrega no fim da sprint um "
     "primeiro modelo preditivo (baseline de regressão logística), reduzindo o "
     "risco técnico do projeto logo no início e validando a viabilidade do "
     "estudo piloto.")

h3("SPRINT 02")
para("HUs: HU03 (avaliação), HU04 (histórico), HU08 (alerta automático).", bold=True)
para("JUSTIFICATIVA: com o cadastro e a rotina já coletados na Sprint 01, agrega a "
     "dimensão de avaliação de leitura (que melhora a precisão do modelo) e "
     "entrega o alerta automático — funcionalidade de alto valor percebido pelo "
     "usuário. O histórico/relatório depende das três fontes de dados já "
     "existentes, completando o fluxo de uso básico do sistema.")

doc.add_page_break()

# ----------------------------------------------------------------------
# 5. ESTUDO PILOTO (cobre a rubrica técnica: metodologia + resultados)
# ----------------------------------------------------------------------
h1("5. ESTUDO PILOTO")
para("Esta seção descreve o estudo piloto que valida a viabilidade da previsão de "
     "risco. O piloto é apresentado em nível de escola, usando um conjunto de dados "
     "sintéticos que reproduz a estrutura e a nomenclatura das variáveis dos "
     "microdados oficiais do INEP (SAEB e Censo Escolar) e do INSE (INEP).")

h2("5.1. Metodologia")
para("Fonte de dados: o estudo piloto utiliza um conjunto de dados sintéticos, "
     "gerado de forma reprodutível (semente fixa), que reproduz a semântica das "
     "variáveis dos microdados oficiais do INEP — nível socioeconômico (INSE), "
     "formação docente, infraestrutura, tamanho de turma e localização. A chave de "
     "integração é o código da escola (CO_ESCOLA). A substituição pelos microdados "
     "reais do SAEB e do Censo Escolar é direta, pois as colunas seguem a mesma "
     "nomenclatura oficial.")
para("Alvo: risco de alfabetização inadequada (binário), definido como o percentual "
     "de alunos abaixo do nível adequado em Língua Portuguesa igual ou superior a "
     "30%.")
para("Pré-processamento: variáveis categóricas codificadas via one-hot e variáveis "
     "numéricas padronizadas (z-score).")
para("Modelos: Regressão Logística (baseline interpretável) comparada a Gradient "
     "Boosting. Avaliação por validação cruzada estratificada de 5 pastas.")
para("Métricas: AUC-ROC (discriminação), accuracy, precisão balanceada, precision, "
     "recall e F1 — adequadas a um problema de classificação binária moderadamente "
     "desbalanceado.")
para("Controle de vazamento: variáveis que definem o alvo (proficiência e percentual "
     "abaixo do adequado) foram removidas das features, evitando data leakage.")

h2("5.2. Resultados")
para("O modelo de Regressão Logística alcançou AUC-ROC de 0,929 e F1 de 0,851; o "
     "Gradient Boosting, AUC-ROC de 0,917 e F1 de 0,841. A baseline interpretável "
     "mostrou desempenho competitivo (ou ligeiramente superior), o que é desejável "
     "para um contexto educacional que exige transparência.")
para("A análise de importância de features confirmou a hipótese: nível "
     "socioeconômico (INSE) e formação docente são os fatores dominantes do risco, "
     "seguidos por efeito regional e tamanho de turma — consistente com a literatura "
     "de fatores associados ao desempenho escolar.")

h2("5.3. Conclusão do piloto")
para("Os resultados indicam que é possível antecipar o risco de alfabetização a "
     "partir de dados contextuais, com um modelo simples e explicável. Isso valida "
     "o produto e orienta a evolução para o nível do aluno (incorporando rotina "
     "individual) nas próximas iterações.")

doc.add_page_break()

# ----------------------------------------------------------------------
# 6. TRABALHOS RELACIONADOS
# ----------------------------------------------------------------------
h1("6. FONTES DE DADOS E TRABALHOS RELACIONADOS")
para("O trabalho se apoia em dados e indicadores oficiais do INEP e se insere na "
     "literatura que associa fatores contextuais ao desempenho escolar e à "
     "predição em educação.")

h2("6.1. Fontes de dados")
para("As variáveis do estudo piloto reproduzem a estrutura e a nomenclatura das "
     "seguintes bases oficiais:")
bullet("SAEB (Sistema de Avaliação da Educação Básica): proficiência em Língua "
       "Portuguesa, número de alunos avaliados e percentual abaixo do nível "
       "adequado.")
bullet("Censo Escolar: matrículas, turmas, dependência administrativa, localização, "
       "infraestrutura (internet, biblioteca, tempo integral) e formação docente.")
bullet("INSE (Indicador de Nível Socioeconômico das Escolas): nível socioeconômico "
       "da escola, principal preditor do risco no modelo.")

h2("6.2. Trabalhos relacionados")
bullet("Estudos com os microdados do SAEB e do Censo Escolar mostram que nível "
       "socioeconômico, infraestrutura e formação docente explicam boa parte do "
       "desempenho em Língua Portuguesa.")
bullet("O Indicador de Nível Socioeconômico (INSE) aparece, na literatura, como um "
       "dos preditores mais consistentes do desempenho escolar.")
bullet("Pesquisas em Educational Data Mining (EDM) e Learning Analytics já aplicam "
       "modelos preditivos à evasão e ao desempenho, o que sustenta a viabilidade "
       "deste trabalho.")
bullet("Aplicações de aprendizado de máquina explicável em políticas públicas "
       "reforçam o requisito de interpretabilidade (RNF02) que adotamos aqui.")
para("O diferencial do LetraCerta está em combinar a predição de risco por escola "
     "com a perspectiva de incorporar a rotina individual da criança (sono, tempo "
     "de tela, leitura em casa), aproximando o modelo da realidade de cada aluno em "
     "vez de olhar apenas para a infraestrutura.")

h1("REFERÊNCIAS")
para("INEP. Microdados do Sistema de Avaliação da Educação Básica (Saeb). Brasília: "
     "Inep, 2023. Disponível em: https://www.gov.br/inep/pt-br/acesso-a-informacao/"
     "dados-abertos/microdados/saeb. Acesso em: 16 dez. 2026.")
para("INEP. Microdados do Censo Escolar da Educação Básica. Brasília: Inep, 2025. "
     "Disponível em: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/"
     "microdados/censo-escolar. Acesso em: 16 dez. 2026.")
para("INEP. Nível Socioeconômico (Inse). Brasília: Inep. Disponível em: "
     "https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/"
     "indicadores-educacionais/nivel-socioeconomico. Acesso em: 16 dez. 2026.")

# ----------------------------------------------------------------------
# Gravação
# ----------------------------------------------------------------------
out = "docs/LetraCerta_Projeto_Integrador.docx"
doc.save(out)
print(f"Documento salvo em: {out}")
