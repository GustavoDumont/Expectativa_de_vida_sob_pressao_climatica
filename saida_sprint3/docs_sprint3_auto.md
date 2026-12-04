
## Sprint 3 – Pré-processamento dos dados

O pré-processamento foi feito no notebook **01_Sprint3_PreProcessamento.ipynb**, usando apenas as duas bases do projeto (riscos climáticos do WRI e expectativa de vida do Banco Mundial). Ele gera as tabelas T19–T29 (`saida_sprint3/tabelas/`), as figuras F15–F19 (`saida_sprint3/figuras/`) e as bases finais `base_cidade_tratada.csv` e `base_pais_tratada.csv`. As técnicas foram escolhidas a partir dos problemas encontrados na análise exploratória da Sprint 2. Nem todas as técnicas possíveis foram aplicadas; cada escolha está justificada abaixo.

### 1. Problemas identificados na base de dados

| # | Problema | Base | Evidência | Impacto |
|---|---|---|---|---|
| 1 | Código −9999 usado como valor | Riscos climáticos | 6.764 linhas (1.691 de valor esperado), todas em drought_days, em 241 cidades de 53 países | 51 países ficariam com média de dias de seca negativa |
| 2 | Riscos inconsistentes entre histórico e futuro | Riscos climáticos | Correlação histórico × +1,5 °C: Twb31_days = −0,46; landsliderisk_days = 0,30 (os demais ≥ 0,8; T21) | Não medem a mesma coisa nos cenários |
| 3 | Linhas redundantes | Riscos climáticos | Aba *Nosso Escopo* repete o histórico; 75,0% das linhas são probabilidades de excedência | Duplicação |
| 4 | Outliers | Riscos climáticos | 712 valores fora do IQR no histórico; o maior percentual em Tmax40_days (22,0%) (T22, F15) | Em geral fenômenos reais |
| 5 | Assimetria forte | Riscos climáticos | 5 riscos com assimetria > 1 (T27) | Prejudica modelos lineares |
| 6 | Redundância entre riscos de temperatura | Riscos climáticos | ρ mínima entre Tmax_highest, Tmax35_days, Tmax40_days, CDD21 = 0,55 | Multicolinearidade |
| 7 | Escalas muito diferentes | Riscos climáticos | Ver mínimo e máximo na T28 | Prejudica Ridge, KNN e PCA |
| 8 | Vírgula decimal perdida | Expectativa de vida | 15.906 números inteiros (ex.: 64049 em vez de 64,049) e 1174 números salvos como texto | Valores errados |
| 9 | Colunas deslocadas | Expectativa de vida | 17 linhas com vírgula no nome do país (ex.: "Gambia, The") (T23b) | Países perdidos ou valores trocados |
| 10 | Picos implausíveis | Expectativa de vida | 11 picos isolados; 2 sem explicação histórica (T23) | Distorce a média |
| 11 | Nomes de cidade com erro | Riscos climáticos (*City info*) | 3 casos (loc_id 38 → Tampico; loc_id 412 → Wad Madani; loc_id 415 → Katodori); ex.: nome gravado como fórmula "=SUMMEWENN(..." | Cidades sem nome |
| 12 | Nomes de países diferentes entre as bases | Ambas | 21 correspondências; sem par: Taiwan | Perda de países na junção |
| 13 | Cobertura desigual | Riscos climáticos | 62 países com uma única cidade; máximo de 189 cidades em um país | O clima do país pode ser o de uma só cidade |

### 2. Técnicas aplicadas e justificativas

#### 2.1 Valores ausentes
- **−9999 → vazio** antes de qualquer média. É um código de ausência; como número gera médias negativas e, trocado por zero, significaria "nenhum dia de seca".
- **Vazios restantes → mediana**, aplicada dentro do Pipeline do modelo (ajustada só no treino). A mediana é robusta à assimetria.
- **Expectativa de vida:** picos sem explicação → vazio → interpolação linear entre anos vizinhos. Quedas ligadas a crises reais (terremoto do Haiti em 2010, genocídio em Ruanda em 1994, fome na Somália em 2011…) foram mantidas.
- **Não aplicado:** excluir cidades com vazios (perderia 241 cidades que têm os outros riscos válidos).

#### 2.2 Outliers
- Identificados pela regra do IQR (T22, F15) e **mantidos**: na maioria são cidades desérticas ou equatoriais, justamente as mais expostas.
- Apenas **erros comprovados** foram tratados (−9999 e picos da expectativa de vida).
- O peso dos extremos foi reduzido pela transformação logarítmica (2.5), e não por exclusão.

#### 2.3 Codificação de variáveis categóricas
- **Faixa de renda:** ordinal (0 a 3) e one-hot (T26); as duas versões serão comparadas nos modelos.
- **Região:** one-hot. **Cenário:** convertido em aquecimento em °C (0,7; 1,5; 2,0; 3,0).
- **País e cidade:** não codificados (alta cardinalidade); usados como chave de ligação (ISO-3 e loc_id).

#### 2.4 Normalização e padronização
- **Padronização z-score** (StandardScaler), ajustada só no treino de cada dobra da validação cruzada (T28, F18).
- **Min-max não foi usado** por ser sensível aos outliers mantidos.

#### 2.5 Seleção e transformação de atributos
- **Removidos:** Twb31_days, landsliderisk_days (inconsistentes), probabilidades de excedência, aba *Nosso Escopo* e coluna *Média* da planilha de expectativa de vida.
- **Índice de calor:** média dos z-scores de Tmax_highest, Tmax35_days, Tmax40_days, CDD21 (referência = histórico).
- **log1p** nos riscos com assimetria > 1: Tmax95pctl_days, arbovirus_days, heatwave_duration, malaria_days, pr90pctl_days (T27, F17).
- **Cidade → país:** média ponderada pela população de 2020 (T24).
- **Ligação entre as bases** pelo código ISO-3.

### 3. Resultados após o pré-processamento

| Item | Antes | Depois | Tratamento |
|---|---|---|---|
| Linhas da base de clima | 669.312 | 167.328 | Só valor esperado; aba Nosso Escopo ignorada |
| Riscos climáticos | 14 | 9 | −2 inconsistentes; 4 de temperatura → índice de calor |
| Valores −9999 (valor esperado) | 1691 | 0 | Convertidos em vazio |
| Países com seca média negativa | 51 | 0 | Efeito do −9999 |
| Linhas deslocadas (expectativa) | 17 | 0 | Nome remontado e valores realinhados |
| Números sem vírgula decimal | 15906 | 0 | Vírgula recolocada |
| Picos implausíveis | 11 | 9 | Corrigidos, exceto crises reais |
| Nomes de cidade com erro | 3 | 0 | Recuperados da aba de indicadores |
| Países nas duas bases | 140 | 139 | Sem par: Taiwan |

**Efeito do tratamento do −9999:** a correlação de Spearman entre dias de seca e expectativa de vida passou de 0,22 (sem tratamento) para 0,04 (tratado) (T25).

**Bases finais:** 996 cidades e 139 países, nos 4 cenários, com 9 variáveis climáticas para os modelos (Tmax95pctl_days, arbovirus_days, drought_days, heatwave_count, heatwave_duration, malaria_days, pr90pctl_days, pr_highest, indice_calor).

![Outliers](saida_sprint3/figuras/F15_outliers_iqr.png)
_Figura 15 – Outliers por risco no histórico, em escala robusta._

![Correlação](saida_sprint3/figuras/F16_correlacao_antes_depois.png)
_Figura 16 – Correlação entre os riscos antes e depois do índice de calor e do log._

![Log](saida_sprint3/figuras/F17_transformacao_log.png)
_Figura 17 – Exemplo de transformação logarítmica._

![Padronização](saida_sprint3/figuras/F18_padronizacao.png)
_Figura 18 – Variáveis antes e depois da padronização._

![Expectativa](saida_sprint3/figuras/F19_expectativa_correcoes.png)
_Figura 19 – Séries de expectativa de vida antes e depois das correções._
