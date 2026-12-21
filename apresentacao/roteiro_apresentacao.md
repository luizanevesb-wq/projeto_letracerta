# LetraCerta — Roteiro da Apresentação (até 10 min)

Arquivo de apoio para a defesa do Projeto Integrador. A apresentação tem 12 slides
(`apresentacao.html`). Abra o HTML no navegador e use **← / →** (ou Espaço) para
navegar. O tempo indicado por bloco soma ~9–10 minutos, deixando folga para
perguntas da banca.

---

## 1. Capa (0:30)

**Falar:**
> Bom dia / boa tarde. Meu nome é Luiza Gante e apresento o LetraCerta: uma
> plataforma que prevê o **risco de alfabetização infantil** a partir de dados
> contextuais e de rotina escolar. Este é o meu projeto integrador da
> Especialização em Ciência de Dados da UTFPR.

**Ponto-chave:** dizer o nome do projeto e a ideia em uma frase logo no início.

---

## 2. O problema (1:00)

**Falar:**
> Alfabetizar na idade certa é um dos maiores preditores de sucesso escolar. No
> Brasil, porém, muitas crianças terminam o 2º ano do Ensino Fundamental ainda
> longe do nível esperado de leitura e escrita. O problema é que essa defasagem
> costuma ser percebida **tarde demais** — de forma reativa, quando já se
> instalou e ficou mais difícil e cara de reverter. Faltam instrumentos que
> cruzem automaticamente os indicadores que o INEP já produz.

**Ponto-chave:** "reativo" → a dor que o projeto resolve.

---

## 3. A solução (0:45)

**Falar:**
> O LetraCerta estima o **risco de alfabetização inadequada no nível da escola**
> — e, numa etapa futura, por criança — a partir de quatro grupos de dados:
> nível socioeconômico (o INSE), formação docente, infraestrutura e tamanho de
> turma. A ideia é substituir a identificação reativa por uma **predição
> precoce**, permitindo que secretarias, gestores e professores direcionem
> recursos e intervenções onde o risco é maior.

---

## 4. Dados (1:00)

**Falar:**
> Para o estudo piloto, usamos um conjunto de **dados sintéticos** que reproduz a
> estrutura e a nomenclatura dos microdados oficiais do INEP: o SAEB
> (proficiência), o Censo Escolar (matrículas, infraestrutura, docentes) e o INSE
> (nível socioeconômico). São 3.000 escolas e 18 variáveis, integradas pela chave
> `CO_ESCOLA`.

**Se a banca perguntar "por que sintético?":**
> Os microdados reais são grandes, exigem cadastro e têm termo de uso próprio.
> Como o dado sintético tem um *ground truth* conhecido, conseguimos **validar o
> modelo** — sabemos quais variáveis importam e conferimos se o modelo as
> recupera. A troca pelos dados reais é direta, pois as colunas seguem a mesma
> nomenclatura.

---

## 5. Metodologia (1:00)

**Falar:**
> O alvo é binário: risco de alfabetização inadequada, definido como **30% ou mais
> dos alunos abaixo do nível adequado** em Língua Portuguesa. Categóricas foram
> codificadas em *one-hot* e numéricas padronizadas. Comparamos **Regressão
> Logística** — nosso baseline interpretável — com **Gradient Boosting**, usando
> validação cruzada estratificada de 5 pastas e métricas fora da amostra.

> Um ponto que quero destacar é o **controle de vazamento**: as variáveis que
> definem o alvo — a proficiência e o percentual de alunos abaixo do adequado —
> foram removidas das features. Se entrassem, o modelo teria AUC ~1,0 e não
> preveria nada. Nós neutralizamos esse risco antes de treinar.

---

## 6. Resultados — métricas (1:00)

**Falar:**
> Os resultados mostram que o modelo **simples já atinge AUC-ROC de 0,929 e F1 de
> 0,851** com Regressão Logística — levemente à frente, ou empatado, com o
> Gradient Boosting (AUC 0,917). Ou seja: para este problema, o modelo
> interpretável não fica devendo nada ao modelo complexo.

---

## 7. Resultados — ROC (0:45)

**Falar:**
> A curva ROC confirma isso visualmente: as duas curvas praticamente se
> sobrepõem, com a Regressão Logística ligeiramente à frente. Isso nos dá
> segurança de que a escolha do modelo simples não sacrifica capacidade de
> discriminação.

---

## 8. Resultados — importância das variáveis (0:45)

**Falar:**
> A análise de importância confirma o que a literatura prevê: o **nível
> socioeconômico (INSE) é o fator dominante** (importância ~0,64), seguido pela
> **formação docente** (percentual de pós-graduados) e por efeitos regionais e
> tamanho de turma. Ver o modelo "descobrir" o INSE é um *sanity check* — valida
> que a previsão faz sentido.

---

## 9. Resultados — INSE por risco (0:45)

**Falar:**
> Complementando, o gráfico mostra a distribuição do INSE por classe de risco:
> as escolas de **menor nível socioeconômico concentram o maior risco**. É a
> evidência que sustenta a mensagem do projeto: direcionar recurso onde o risco é
> estruturalmente maior.

---

## 10. Por que o modelo simples? (0:45)

**Falar:**
> Então por que escolher Regressão Logística e não o modelo mais sofisticado? Por
> três razões: as relações no nosso ground truth são aproximadamente lineares;
> o problema não exige capturar interações complexas; e, para uso educacional,
> **explicar o porquê** da predição vale mais do que ganhar 1–2% de AUC.
> Escolher o modelo simples quando ele empata é, em si, uma boa decisão de
> engenharia.

---

## 11. Riscos e mitigação (0:45)

**Falar:**
> De forma honesta, o projeto tem riscos. O INSE sendo dominante pode reproduzir
> desigualdades estruturais — nossa resposta é usar o modelo para **direcionar
> recurso, não punir escola**, e exigir explicabilidade. Também tratamos: a
> possível divergência dos dados sintéticos (troca pelos microdados reais), a
> LGPD para dados de menores (consentimento e anonimização) e a qualidade dos
> dados de rotina (validação na coleta).

---

## 12. Fechamento (0:30)

**Falar:**
> Em resumo, o LetraCerta prova que é possível antecipar o risco de alfabetização
> com um modelo simples e explicável, usando os indicadores que o INEP já produz.
> Os próximos passos são trocar pelo dado real, construir o dashboard de
> recomendações e incorporar a rotina individual da criança. O código e os dados
> estão no GitHub e o vídeo da apresentação no link do slide.

> Obrigada. Fico à disposição para perguntas.

---

## Síntese do resultado final (o "so what" do projeto)

**Mensagem central:**
> É possível prever o risco de alfabetização no nível da escola com um modelo
> simples e explicável — e os fatores que o modelo destaca são exatamente os que
> a literatura já apontava.

**Os números:**
- Regressão Logística: **AUC-ROC 0,929 · F1 0,851**
- Gradient Boosting: AUC-ROC 0,917 · F1 0,841
- Importância: **INSE dominante (~0,64)**, depois formação docente (~0,13)

**Os 3 pontos do resultado:**
1. **É viável** — um modelo simples atinge AUC 0,93 (acerta a ordem de risco de 92,9% dos pares).
2. **O simples ganha** — a Regressão Logística empata/fica à frente do Gradient Boosting; para uso educacional, interpretabilidade vale mais que 1% de AUC.
3. **É coerente** — o modelo "descobriu sozinho" INSE + formação docente como fatores dominantes (sanity check).

**Frase de fechamento pronta:**
> "O piloto validou a viabilidade do LetraCerta: com um modelo simples e
> explicável, alcançamos AUC 0,929 e confirmamos o INSE e a formação docente como
> fatores dominantes. Os próximos passos são os microdados reais e o dashboard."

---

## Perguntas prováveis da banca (ensaiar em voz alta)

- **"Por que dados sintéticos?"** → ver slide 4.
- **"Por que INSE é o mais importante?"** → é o achado mais replicado na
  literatura; sintetiza renda, escolaridade dos pais e acesso a bens. Não *causa*
  a alfabetização, mas é o maior preditor observável no nível da escola.
- **"Por que AUC e não accuracy?"** → com ~53% de positivos, accuracy engana;
  AUC mede discriminação independente do limiar, F1 equilibra precisão e recall.
- **"Como evitou data leakage?"** → removemos `P_ABAIXO_ADEQUADO` e as colunas de
  proficiência, que definem o alvo.
- **"O modelo é justo?"** → o INSE pode reproduzir desigualdade; mitigamos usando
  para direcionar recurso e exigindo explicabilidade (limitação assumida).

---

## Glossário das métricas (explicar com calma se a banca perguntar)

**AUC-ROC não é acurácia.** São duas coisas diferentes:

- **Acurácia** = "de todas as escolas, quantas acertei o rótulo?" → acertou **84 em 100**.
  - *Fraqueza:* engana quando as classes são desbalanceadas. Com ~53% de risco, um
    modelo que chuta "todo mundo é risco" já teria ~53% de acurácia sem prever nada.
- **AUC-ROC** = "o modelo **separa** bem risco × sem risco?" → **0,929**.
  - *Significado:* sorteando uma escola de risco e uma sem risco, o modelo dá nota
    maior para a de risco em **92,9% das vezes**.
  - *Escala:* 0,5 = moeda (não sabe nada) · 1,0 = separação perfeita.

**Analogia:** o modelo ordena as escolas da "menos arriscada" à "mais arriscada". O AUC
mede a chance de uma escola de risco verdadeira aparecer **à frente** de uma sem risco
nessa fila. 92,9% das vezes ela aparece à frente → a fila está quase perfeita.

**Precisão, Recall e F1:**
- **Precisão** = das escolas que marquei como risco, quantas eram risco de verdade
  (evita *alarme falso*).
- **Recall** = das escolas que eram risco de verdade, quantas eu consegui pegar
  (evita *deixar passar*).
- **F1** = média harmônica dos dois — equilibra "não marcar demais" e "não deixar passar".

**Frase pronta para a defesa:**
> "Usei AUC-ROC porque a base é moderadamente desbalanceada. AUC 0,929 significa que o
> modelo coloca uma escola em risco acima de uma sem risco em 92,9% das vezes,
> independente do limiar de corte — ao contrário da acurácia."

---

## Pendências

- [ ] **Link do GitHub** — inserir o link definitivo do repositório no slide 12
      e na seção "Links" do `main.tex` (hoje: `github.com/luizanevesb-wq`).
- [ ] **Link do vídeo** — inserir no slide 12 e no `main.tex`.
