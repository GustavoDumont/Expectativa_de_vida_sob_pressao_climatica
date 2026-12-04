---
title: 'EXPECTATIVA DE VIDA SOB PRESSÃO CLIMÁTICA – Sprint 3'
---

## EXPECTATIVA DE VIDA SOB PRESSÃO CLIMÁTICA

_Em busca de regiões que apresentam maior vulnerabilidade em cenários de aquecimento global_

**Ana Madsen da Matta M Safe, 1674541@pucminas.edu.br**
**Guilherme Borges, 1556067@pucminas.edu.br**
**Gustavo Freitas Gomes Dumont, 1688624@pucminas.edu.br**
**Isabella Cristina Timóteo dos Santos, 1142945@pucminas.edu.br**
**Thainara Santos Rosa, 1301571@pucminas.edu.br**

Professor:
**Prof. Gabriel Barbosa de Fonseca**

_Curso de Ciência de Dados, Unidade Praça da Liberdade_

_Instituto de Informática e Ciências Exatas – Pontifícia Universidade Católica de Minas Gerais (PUC Minas), Belo Horizonte – MG – Brasil_

_**Resumo**. Este trabalho aplica Ciência de Dados à relação entre riscos climáticos e expectativa de vida. A fonte principal reúne projeções de 14 riscos climáticos para 996 cidades de 140 países, no período histórico (1995–2014) e nos cenários de aquecimento de 1,5 °C, 2,0 °C e 3,0 °C. Ela foi enriquecida com a expectativa de vida ao nascer do Banco Mundial e, como apoio, com a região e a faixa de renda dos países. A análise exploratória (Sprint 2) confirmou que o calor extremo cresce de forma consistente com o aquecimento: a duração média da maior onda de calor passa de 14,0 para 24,3 dias, e 13,1% das cidades chegam a pelo menos 30 dias no cenário de 3,0 °C. Ela também revelou problemas de qualidade que afetavam o primeiro modelo. Na Sprint 3, esses problemas foram tratados no pré-processamento: conversão de 6.764 códigos −9999 em valores ausentes, remoção de dois riscos inconsistentes entre o histórico e o futuro, recuperação de 15.906 valores de expectativa de vida que haviam perdido a vírgula decimal, realinhamento de 17 linhas deslocadas, criação de um índice de calor, transformação logarítmica e padronização. Com a base tratada, um modelo que usa apenas os riscos climáticos explica no máximo 34% das diferenças de expectativa de vida entre países (R² = 0,34), contra 71% quando a faixa de renda é incluída. Testes adicionais mostraram que o pouco que o clima explica além da renda não se separa da região: numa região que o modelo não viu no treino, o clima sozinho erra mais do que a média, e os riscos climáticos permitem identificar a região de um país em 64% dos casos. Também mostraram que o mesmo risco pesa mais nos países pobres (um aumento de dias favoráveis à malária está associado a −3,4 anos na renda baixa e a −1,7 na alta) e que o ganho de expectativa de vida previsto para a África Subsaariana vinha de três variáveis com sinal invertido. Sem elas, todos os modelos concordam em uma perda pequena e crescente com o aquecimento: cerca de 0,4 ano a +3,0 °C, em todas as regiões._

### Introdução

Este trabalho tem como tema a relação entre risco climático e desenvolvimento humano. Ele cruza projeções climáticas urbanas com indicadores de saúde e condições socioeconômicas dos países para caracterizar a exposição e a vulnerabilidade de diferentes cidades e regiões em cenários de aquecimento global. A seguir, apresentam-se a contextualização, o problema, os objetivos e as justificativas do trabalho.

#### Contextualização

As mudanças climáticas são hoje um dos principais desafios ambientais, sociais e econômicos. Em 2024, as emissões globais de dióxido de carbono vindas de combustíveis fósseis foram estimadas em **37,4 bilhões de toneladas**, um novo recorde. Somadas às emissões por mudança no uso da terra, chegaram a cerca de **41,6 bilhões de toneladas de CO₂** [1].

Esses efeitos pesam especialmente nas áreas urbanas, onde se concentram a população, a infraestrutura e a atividade econômica. O Painel Intergovernamental sobre Mudanças Climáticas (IPCC) afirma que os riscos para as populações e os ativos urbanos aumentaram, sobretudo nas cidades com menor capacidade de adaptação. Entre esses riscos estão ondas de calor, secas, chuvas extremas, deslizamentos e mudanças nas condições ambientais que favorecem a transmissão de doenças [2].

Uma análise do World Resources Institute (WRI) com 996 grandes cidades mostrou diferenças significativas entre os cenários de aquecimento de **1,5 °C e 3 °C**. A duração média da maior onda de calor anual poderia passar de **16,3 para 24,5 dias**, e mais de 16% das cidades poderiam ter ondas de calor de pelo menos um mês no cenário de **3 °C** [3][4]. A base usada neste projeto é exatamente esse conjunto de dados do WRI. A análise exploratória da equipe reproduziu a ordem de grandeza do resultado: a média passa de 16,1 dias (1,5 °C) para 24,3 dias (3,0 °C), e 13,1% das cidades chegam a 30 dias ou mais (item 3 da Descrição de dados).

As mudanças climáticas também ameaçam a saúde. A Organização Mundial da Saúde estima que elas podem **causar cerca de 250 mil mortes adicionais por ano entre 2030 e 2050, considerando apenas desnutrição, malária, doenças diarreicas e estresse térmico** [5].

Nesse contexto, este trabalho se insere nas áreas de Ciência de Dados, análise ambiental, saúde pública e desenvolvimento humano. A base principal contém projeções de riscos climáticos para 996 cidades em diferentes cenários de aquecimento. A base de expectativa de vida do Banco Mundial é o enriquecimento social e de saúde, e é dela que vem a variável-alvo. Como apoio, usamos a classificação de região e de renda dos países, que permite separar o efeito do clima do efeito do desenvolvimento econômico.

#### Problema

Já existem bases robustas com projeções de risco climático por cidade em diferentes cenários de aquecimento, assim como bases históricas de expectativa de vida por país. Em geral, porém, essas informações são analisadas separadamente, e não se verifica se os países mais expostos a riscos climáticos também têm piores indicadores de saúde e longevidade. O problema deste trabalho é investigar se existe relação entre o nível de exposição climática projetado para as cidades e a expectativa de vida dos países a que elas pertencem. A ideia é identificar se os países cujas cidades terão maior risco climático no futuro coincidem com os países que já enfrentam maiores desafios de saúde e desenvolvimento humano.

#### Objetivo geral

O objetivo geral é **avaliar, a partir das projeções de 14 riscos climáticos para 996 cidades e da expectativa de vida ao nascer dos respectivos países, se e quanto as diferentes categorias de risco climático se associam à expectativa de vida**. A partir dessa investigação, busca-se desenvolver um modelo preditivo capaz de estimar a variação da expectativa de vida nos cenários de 1,5 °C, 2,0 °C e 3,0 °C e de indicar quais fatores climáticos mais pesam nessa estimativa.

##### Objetivos específicos

- Caracterizar a distribuição dos riscos climáticos por cidade, região e cenário de aquecimento, identificando quais riscos mais se intensificam entre o período histórico e o cenário de 3,0 °C.
- Medir a associação entre cada risco climático e a expectativa de vida dos países, separando esse efeito do efeito socioeconômico.
- Comparar modelos de regressão (linear e baseados em árvores), com e sem variáveis de renda, para quantificar a contribuição do clima na explicação da expectativa de vida.
- Identificar riscos que, embora intensos, não se associam diretamente à expectativa de vida, além de inconsistências nos dados que possam distorcer as conclusões.

#### Justificativas

O tema se justifica, antes de tudo, pela urgência do problema. As mudanças climáticas já não são um futuro distante: elas já influenciam os padrões de saúde, a mortalidade, a produtividade econômica e a desigualdade entre regiões. Entender de forma quantitativa como a exposição climática projetada se relaciona com indicadores de saúde contribui em duas frentes. No campo acadêmico, aplica técnicas de Ciência de Dados a um problema real e multidimensional. No campo social, oferece evidências que podem orientar políticas públicas de adaptação.

Do ponto de vista metodológico, há bases públicas robustas e complementares: as projeções climáticas urbanas do WRI e os indicadores de saúde e desenvolvimento do Banco Mundial. Integrá-las, porém, exige atenção à diferença de granularidade (cidade × país), à compatibilização dos nomes de países e à qualidade dos dados. Isso justifica a ênfase das Sprints 2 e 3 na análise exploratória e no pré-processamento antes de qualquer modelo definitivo. Os objetivos 2 e 3 se justificam porque, sem controlar a renda, um modelo tende a atribuir ao clima diferenças que, na verdade, são econômicas.

### Público-alvo

A análise dos resultados gerados pelo modelo se destina principalmente a pessoas interessadas em entender como as mudanças climáticas podem afetar a expectativa de vida e a vulnerabilidade de diferentes regiões. O público pode ter níveis variados de conhecimento sobre clima, saúde, geografia e tecnologia.

- **Estudantes**: buscam informações para trabalhos escolares e estudos. Têm conhecimentos básicos de tecnologia e podem saber pouco sobre análise de dados climáticos.
- **Professores e pesquisadores**: têm mais familiaridade com informações científicas, gráficos e dados. Podem usar a aplicação em pesquisas, aulas e comparações entre regiões.
- **Público geral**: pessoas interessadas em saber como o aquecimento global pode afetar diferentes lugares. Têm conhecimentos variados sobre o assunto e precisam de uma interface simples e intuitiva.
- **Profissionais e gestores públicos**: podem usar os dados para entender quais regiões são mais vulneráveis e apoiar o planejamento de ações relacionadas às mudanças climáticas.

![Mapa de empatia](https://hackmd.io/_uploads/HJyMBZ5FGx.png)

![Persona](https://hackmd.io/_uploads/rky6Pb5tzg.png)

### Análise exploratória dos dados

A análise exploratória foi feita em Python (pandas, NumPy e Matplotlib) no notebook `EDA_Sprint2_Clima_ExpectativaVida.ipynb`, que gera as figuras F01–F14 (pasta `figuras/`) e as tabelas T01–T18 (pasta `tabelas/`) citadas nesta seção. O modelo-teste da Sprint 2 foi desenvolvido no notebook `Modelo_Preditivo_Clima_ExpectativaVida.ipynb`, com scikit-learn, e aplicado no KNIME.

#### Dicionário de dados

O projeto usa **uma fonte principal e fontes de enriquecimento e apoio**:

| # | Base | Papel | Granularidade | Onde foi usada |
|---|---|---|---|---|
| 1 | **Riscos Climáticos Mundial** (WRI), aba _Hazard indicators_ | Fonte principal | cidade × risco × cenário × modelo × indicador × limiar | EDA, pré-processamento e modelos |
| 2 | **City info** (aba da mesma planilha): região e renda do Banco Mundial e população de 2020 | Apoio | cidade | EDA, pré-processamento e modelos |
| 3 | **Expectativa de Vida Mundial** (Banco Mundial, indicador SP.DYN.LE00.IN) | Enriquecimento (variável-alvo) | país × ano | EDA, pré-processamento e modelos |
| 4 | **Indicadores socioeconômicos do Banco Mundial** (API WDI): PIB per capita PPC, gasto com saúde, água potável e população urbana | Apoio | país (média 1995–2014) | Apenas no modelo-teste da Sprint 2 |

As bases _Carbono Completa Mundial_, _Desenvolvimento Humano Brasil_ e _Informações Regiões Brasil_, previstas na Sprint 1, **não foram utilizadas**. Elas foram retiradas do escopo porque têm granularidade incompatível (série global anual e indicadores de estados e municípios brasileiros) com a unidade de análise do modelo, que é o país ou a cidade.

A partir da Sprint 3, a análise usa **apenas as bases 1, 2 e 3**. Os indicadores socioeconômicos da API do Banco Mundial ficaram restritos ao modelo-teste da Sprint 2, para que o efeito dos riscos climáticos pudesse ser medido sem depender de fontes externas.

##### Base principal: Riscos Climáticos Mundial

A base contém médias e desvios-padrão das estimativas de 14 indicadores de risco climático para 996 cidades, calculados para o período histórico recente (1995–2014) e para três níveis de aquecimento global em relação ao período pré-industrial (1,5 °C, 2,0 °C e 3,0 °C). As estimativas vêm de modelos climáticos globais (CMIP6). Cada combinação cidade × risco usa os **3 modelos mais bem ranqueados** (model_rank 1 a 3), escolhidos entre 9 modelos. Os indicadores aparecem de duas formas: valor esperado (expectedvalue) e probabilidade de exceder um limiar (exceedanceprob) [3][4].

| Atributo | Significado | Tipo |
|---|---|---|
| loc_id | Identificador único da cidade (0 a 995) | Inteiro / categórico |
| city | Nome da cidade | Textual |
| country | País da cidade | Categórico nominal (140 categorias) |
| latitude / longitude | Centroide da área metropolitana (GHS Urban Centre Database) | Real |
| hazard | Risco climático (14 categorias, tabela abaixo) | Categórico nominal |
| scenario | 1995 - 2014, 1.5C, 2.0C, 3.0C | Categórico ordinal |
| model | Modelo climático (9 categorias, ex.: MIROC-ES2L, FGOALS-g3, MRI-ESM2-0) | Categórico nominal |
| model_rank | Posição do modelo para aquela cidade e risco (1 a 3) | Inteiro ordinal |
| indicator | expectedvalue ou exceedanceprob | Categórico binário |
| threshold | Limiar da probabilidade de excedência (vazio para expectedvalue) | Real |
| mean_estimate | Estimativa média do indicador (−9999 = ausente) | Real |
| stdev_estimate | Desvio-padrão da estimativa (−9999 = ausente) | Real |

| Risco | Significado | Unidade | Grupo |
|---|---|---|---|
| Tmax_highest | Maior temperatura máxima do ano | °C | Calor |
| Tmax35_days / Tmax40_days | Dias por ano com máxima ≥ 35 °C / ≥ 40 °C | dias/ano | Calor |
| Tmax95pctl_days | Dias com máxima ≥ percentil 95 local | dias/ano | Calor |
| CDD21 | Graus-dia de resfriamento (base 21 °C) | °C·dia | Calor / energia |
| Twb31_days | Dias com temperatura de bulbo úmido ≥ 31 °C | dias/ano | Calor úmido / saúde |
| heatwave_duration | Duração da maior sequência de ≥ 3 dias acima do percentil 90 local | dias | Calor |
| heatwave_count | Número de ondas de calor por ano | ocorrências/ano | Calor |
| malaria_days | Dias com temperatura ideal para o mosquito da malária | dias/ano | Saúde (vetores) |
| arbovirus_days | Dias com temperatura ideal para mosquitos de arboviroses | dias/ano | Saúde (vetores) |
| pr_highest | Precipitação no dia mais chuvoso do ano | mm | Chuva |
| pr90pctl_days | Dias com chuva ≥ percentil 90 local | dias/ano | Chuva |
| drought_days | Dias com índice padronizado de precipitação ≤ −1 | dias/ano | Seca |
| landsliderisk_days | Dias com chuva acumulada elevada em cidades suscetíveis a deslizamentos | dias/ano | Desastres |

##### Base de apoio: City info

| Atributo | Significado | Tipo |
|---|---|---|
| loc_id, city, country, latitude, longitude | Identificação da cidade (chave de ligação com a base principal) | Inteiro / textual / real |
| World_Bank_region | Região do Banco Mundial (7 categorias) | Categórico nominal |
| World_Bank_country_income_level | Faixa de renda do país (baixa, média-baixa, média-alta, alta) | Categórico ordinal |
| population_2020 | População da área urbana em 2020 (GHS-POP) | Real |

##### Enriquecimento: Expectativa de Vida Mundial (Banco Mundial)

| Atributo | Significado | Tipo |
|---|---|---|
| Country Name | Nome do país ou agregado | Textual |
| Country Code | Código ISO-3 do país ou código do agregado (chave de ligação) | Categórico |
| Indicator Name / Indicator Code | _Life expectancy at birth, total (years)_ / SP.DYN.LE00.IN | Textual (constante) |
| 1960 … 2024 | Expectativa de vida ao nascer no ano, em anos | Real |

A variável-alvo dos modelos é a **média da expectativa de vida de 1995 a 2014** de cada país, o mesmo período do cenário histórico do clima.

##### Apoio (somente Sprint 2): indicadores socioeconômicos do Banco Mundial

| Código | Variável no projeto | Significado | Tipo |
|---|---|---|---|
| NY.GDP.PCAP.PP.KD | log_pib_pc_ppc | PIB per capita em paridade de poder de compra (US$ constantes), em log | Real |
| SH.XPD.CHEX.GD.ZS | gasto_saude_pct_pib | Gasto corrente com saúde (% do PIB) | Real (%) |
| SH.H2O.BASW.ZS | agua_potavel_pct | População com acesso a água potável básica (%) | Real (%) |
| SP.URB.TOTL.IN.ZS | pop_urbana_pct | População urbana (% do total) | Real (%) |

##### Bases tratadas (Sprint 3)

O pré-processamento gera duas bases finais, usadas por todos os modelos a partir desta sprint:

| Arquivo | Linhas | Conteúdo principal |
|---|---|---|
| `saida_sprint3/bases/base_cidade_tratada.csv` | 991 cidades × 4 cenários | loc_id, city, country, iso, regiao, renda, renda_ordinal, colunas one-hot da renda, pop, latitude, longitude, capital, seca_com_9999, scenario, aquecimento_C, 12 riscos, indice_calor, expectativa_vida |
| `saida_sprint3/bases/base_pais_tratada.csv` | 139 países × 4 cenários | iso, country, regiao, renda, capital, n_cidades, pop_cidades, cidades_sem_dado_seca, scenario, aquecimento_C, 12 riscos (média ponderada pela população), indice_calor, expectativa_vida, anos válidos, expectativa de 2014 e 2024 |
| `saida_sprint3/bases/expectativa_anual_corrigida.csv` | 139 países × 65 anos | Expectativa de vida corrigida de 1960 a 2024 |

#### Descrição de dados

##### Procedimento

As estatísticas foram calculadas **depois** do tratamento mínimo: −9999 convertido em nulo e valores da expectativa de vida recuperados. Como os riscos têm unidades diferentes, cada risco foi descrito separadamente, e expectedvalue e exceedanceprob foram analisados em separado. Para descrever as cidades, tiramos a média dos 3 modelos de cada cidade, risco e cenário. Assim, cada cidade conta uma vez só.

- **Numéricas**: n válidos, nulos, média, mediana, desvio-padrão, mínimo, Q1, Q3, máximo, IQR, coeficiente de variação, histogramas e boxplots.
- **Categóricas**: número de categorias, moda, frequência absoluta e relativa, ausentes e gráficos de barras.

##### 1. Estrutura e cobertura da base principal

| Item | Resultado |
|---|---|
| Linhas da aba _Hazard indicators_ | 669.312 (13 colunas) |
| Linhas da aba _Nosso Escopo_ | 167.328, **idênticas** ao cenário histórico da aba principal |
| Cidades / países / riscos / modelos | 996 / 140 / 14 / 9 |
| Linhas por cenário | 167.328 em cada um dos 4 cenários (cobertura balanceada) |
| expectedvalue × exceedanceprob | 25% × 75% das linhas |
| Duplicidades na chave (cidade, risco, cenário, modelo, indicador, limiar) | 0 |
| Valores ausentes reais | só em threshold (vazio por definição em expectedvalue) |
| Valores −9999 | 6.764 linhas, **todas em drought_days** (241 cidades de 53 países) |

| Atributo | Categorias | Moda | Freq. da moda | % |
|---|---|---|---|---|
| country | 140 | India | 127.008 | 18,98 |
| city | 993 | Hyderabad | 1.344 | 0,20 |
| hazard | 14 | (todos iguais) | 47.808 | 7,14 |
| scenario | 4 | (todos iguais) | 167.328 | 25,00 |
| model | 9 | MIROC-ES2L | 110.016 | 16,44 |
| indicator | 2 | exceedanceprob | 501.984 | 75,00 |

![Cobertura](figuras/F01_cobertura_cenarios_modelos.png)
_Figura 1 – Linhas por cenário e tipo de indicador; número de cidades atendidas por cada modelo climático._

![Cidades](figuras/F02_cidades_regiao_renda_pais.png)
_Figura 2 – Distribuição das 996 cidades por região, faixa de renda do país e país._

**Interpretação.** A cobertura entre cenários é perfeitamente balanceada: as mesmas cidades, riscos e modelos aparecem nos quatro cenários. A aba _Nosso Escopo_ é redundante e pode ser descartada. A distribuição geográfica, por outro lado, é **muito desigual**: Índia (189) e China (158) concentram 35% das cidades; Leste Asiático e Pacífico (258) e Sul da Ásia (231) somam 49%; e 62 dos 140 países têm uma única cidade. Para o modelo por país, isso significa que, em quase metade dos países, a "exposição climática nacional" é, na prática, a de uma só metrópole. Há ainda 3 nomes de cidade repetidos em países diferentes (Valencia, Barcelona, Hyderabad) e registros com nome inválido na aba _City info_. Por isso, as ligações são feitas por loc_id e código do país, nunca pelo nome.

##### 2. Riscos no cenário histórico (1995–2014)

| Risco | n | Média | Mediana | DP | Mín | Q1 | Q3 | Máx | CV % |
|---|---|---|---|---|---|---|---|---|---|
| Tmax_highest (°C) | 996 | 36,41 | 36,05 | 5,04 | 18,87 | 32,94 | 39,73 | 50,45 | 13,9 |
| Tmax35_days | 996 | 31,69 | 6,50 | 48,20 | 0 | 0 | 54,52 | 269,65 | 152,1 |
| Tmax40_days | 996 | 8,11 | 0 | 20,73 | 0 | 0 | 2,66 | 146,26 | 255,5 |
| Tmax95pctl_days | 996 | 38,95 | 37,58 | 19,74 | 0 | 33,59 | 41,27 | 365 | 50,7 |
| CDD21 | 996 | 1.105,7 | 950,0 | 852,2 | 0 | 311,2 | 1.856,5 | 3.431,4 | 77,1 |
| heatwave_duration | 996 | 14,00 | 11,79 | 17,70 | 0 | 9,64 | 14,59 | 365 | 126,5 |
| heatwave_count | 996 | 4,52 | 4,59 | 1,14 | 0 | 3,87 | 5,22 | 9,43 | 25,2 |
| malaria_days | 996 | 114,46 | 77,56 | 97,86 | 0 | 52,65 | 150,68 | 365 | 85,5 |
| arbovirus_days | 996 | 71,55 | 45,97 | 75,61 | 0 | 12,60 | 100,39 | 347,83 | 105,7 |
| drought_days | 901 | 114,61 | 115,10 | 49,53 | 17,72 | 76,73 | 152,89 | 265,10 | 43,2 |
| pr_highest (mm) | 996 | 41,18 | 39,01 | 19,28 | 0 | 27,24 | 51,38 | 135,68 | 46,8 |
| pr90pctl_days | 996 | 39,06 | 37,02 | 12,02 | 0 | 35,48 | 38,78 | 142,52 | 30,8 |
| landsliderisk_days | 996 | 20,03 | 18,59 | 9,77 | 0 | 17,30 | 20,16 | 142,40 | 48,8 |
| Twb31_days | 996 | 109,37 | 0 | 148,19 | 0 | 0 | 280,96 | 365 | 135,5 |

_Tabela completa por cenário: `tabelas/T04_descritiva_risco_cenario.csv`._

![Histogramas](figuras/F03_histogramas_riscos_historico.png)
_Figura 3 – Histogramas dos principais riscos no cenário histórico (média dos modelos por cidade)._

**Interpretação.** Os indicadores de calor extremo têm **forte assimetria à direita**: em Tmax35_days, a média (31,7) é quase cinco vezes a mediana (6,5), e em Tmax40_days a mediana é zero (63% das cidades não têm nenhum dia ≥ 40 °C). O calor extremo, portanto, se concentra em um grupo pequeno de cidades (Oriente Médio, Sahel e norte da Índia, Figura 9). Por isso, a mediana e os quartis descrevem a "cidade típica" melhor do que a média, e transformações (log) ou modelos baseados em árvores são indicados. malaria_days é bimodal: há um bloco de cidades tropicais perto de 365 dias e um bloco de cidades temperadas abaixo de 100, reflexo da forte dependência da latitude. drought_days é o único risco com distribuição aproximadamente simétrica, mas tem 95 cidades sem valor (código −9999) no histórico. heatwave_duration tem 10 cidades acima de 93 dias, a maioria litorânea ou tropical, com pouca variação de temperatura (ex.: Ibagué, com 365 dias, e Cagayan de Oro, com 274). Esses valores inflam a média e o desvio.

![Excedência e incerteza](figuras/F04_excedencia_e_incerteza.png)
_Figura 4 – Distribuição das probabilidades de excedência e da incerteza relativa (desvio/média) das projeções._

As probabilidades de excedência se concentram nos extremos: 47% das linhas valem 0,05, o piso usado pela fonte. Elas carregam, portanto, pouca informação adicional ao valor esperado, o que justifica usar só expectedvalue. A incerteza de cada projeção é moderada (coeficiente de variação mediano de 0,11).

##### 3. Comparação entre cenários de aquecimento

![Boxplots](figuras/F05_boxplots_cenarios.png)
_Figura 5 – Boxplots por cenário (histórico, 1,5 °C, 2,0 °C e 3,0 °C)._

| Risco | Mediana hist. | Mediana 3,0 °C | Δ médio (3,0 °C − hist.) | % cidades que pioram | Corr. hist × 1,5 °C |
|---|---|---|---|---|---|
| CDD21 | 950,0 | 1.210,4 | +219,7 | 99,4 | 0,999 |
| Tmax95pctl_days | 37,6 | 57,4 | +25,6 | 99,4 | 0,929 |
| Tmax_highest (°C) | 36,0 | 37,3 | +1,17 | 99,2 | 0,998 |
| heatwave_duration | 11,8 | 18,5 | +10,3 | 98,0 | 0,926 |
| heatwave_count | 4,6 | 6,3 | +1,9 | 92,7 | 0,870 |
| Tmax35_days | 6,5 | 14,4 | +10,3 | 80,8 | 0,998 |
| pr_highest (mm) | 39,0 | 42,7 | +3,1 | 71,9 | 0,981 |
| arbovirus_days | 46,0 | 50,4 | +8,4 | 63,8 | 0,993 |
| malaria_days | 77,6 | 74,1 | **−10,2** | 41,2 | 0,997 |
| drought_days | 115,1 | 110,5 | −6,4 | 31,3 | 0,966 |
| landsliderisk_days | 18,6 | **0,0** | −11,0 | 32,1 | **0,304** |
| Twb31_days | 0,0 | 0,0 | −31,8 | 40,8 | **−0,463** |

**Interpretação.** O resultado esperado na Sprint 1 se confirma para os **indicadores de calor**: a distribuição inteira se desloca para cima de forma monotônica (histórico < 1,5 < 2,0 < 3,0 °C), e mais de 90% das cidades pioram em temperatura máxima, dias acima do percentil 95, graus-dia de resfriamento e ondas de calor. A duração média da maior onda de calor sobe de 14,0 (histórico) para 16,1, 18,2 e 24,3 dias, e a parcela de cidades com ondas de pelo menos 30 dias vai de 2,4% para 13,1%, na mesma ordem de grandeza publicada pelo WRI.

Os riscos de **saúde por vetores** se comportam de outra forma. arbovirus_days cresce pouco, e malaria_days **diminui** em 57% das cidades no cenário de 3,0 °C. Isso é coerente com a biologia: em regiões já muito quentes, a temperatura passa da faixa ideal do mosquito. Como malaria_days é a variável climática mais associada à baixa expectativa de vida entre países (item 8), a sua queda em cenários quentes leva o modelo a prever **ganho** de expectativa de vida em regiões tropicais.

![Consistência](figuras/F06_consistencia_historico_futuro.png)
_Figura 6 – Correlação, por cidade, entre o histórico e o cenário de 1,5 °C, e dispersão dos dois riscos inconsistentes._

**Inconsistência relevante encontrada.** Para uma mesma cidade, o valor no histórico e no cenário de 1,5 °C deveria ser muito parecido; em 12 dos 14 riscos, a correlação é ≥ 0,87. Dois riscos fogem completamente a esse padrão:

- **Twb31_days** (correlação −0,46): 316 cidades passam de mais de 200 dias no histórico para menos de 10 a 1,5 °C, e 369 fazem o caminho inverso. Os valores não são fisicamente plausíveis: Oslo e Estocolmo têm cerca de 280–290 dias de bulbo úmido ≥ 31 °C no histórico, enquanto Vancouver, Toronto e Montreal têm 270–320 dias nos cenários futuros (`tabelas/T07_exemplos_twb31.csv`).
- **landsliderisk_days** (correlação 0,30): 0,7% das cidades têm valor zero no histórico, contra 57,6% nos cenários futuros. A mudança vem do método de cálculo, não do clima.

As duas variáveis foram removidas no pré-processamento (Sprint 3).

##### 4. Divergência entre modelos climáticos

![Divergência](figuras/F07_divergencia_modelos.png)
_Figura 7 – Coeficiente de variação mediano entre os 3 modelos de cada cidade, por risco e cenário._

A concordância entre modelos é alta para Tmax_highest (CV ≈ 0,01) e CDD21 (≈ 0,05), e baixa para Tmax40_days (≈ 0,26 a 0,33), heatwave_duration (≈ 0,20 a 0,23) e drought_days (≈ 0,15 a 0,19). A divergência cresce do histórico para o cenário de 3,0 °C em quase todos os riscos. Os riscos baseados em contagem de dias extremos carregam mais incerteza e devem ser lidos como tendência, não como valor exato.

##### 5. Distribuição geográfica e relação entre riscos

![Saúde por região](figuras/F08_saude_por_regiao.png)
_Figura 8 – Dias favoráveis à malária e às arboviroses no histórico, por região._

![Mapa](figuras/F09_mapa_calor.png)
_Figura 9 – Dias com máxima ≥ 35 °C no histórico e aumento no cenário de 3,0 °C._

![Correlação entre riscos](figuras/F10_correlacao_riscos.png)
_Figura 10 – Correlação de Spearman entre os riscos (cidades, histórico; sem Twb31_days e landsliderisk_days)._

**Interpretação.** O risco de saúde por vetores é fortemente regional: a mediana de malaria_days é de 211 dias na África Subsaariana, 117 na América Latina e Caribe e 108 no Sul da Ásia, contra 21 na Europa e Ásia Central. O mapa mostra que o maior **aumento** de dias ≥ 35 °C a 3,0 °C não ocorre nas cidades que já são as mais quentes, e sim em cidades tropicais da América do Sul e do Oriente Médio (Ciudad Guayana, +85,7 dias; Cuiabá, +67,6; Maracaibo, +66,7). Na matriz de correlação, os indicadores de temperatura (Tmax_highest, Tmax35_days, Tmax40_days, CDD21) são muito correlacionados entre si, o que indica **redundância** e motivou a criação de um índice de calor na Sprint 3.

##### 6. Outliers (regra do IQR)

| Risco | Limite superior | Outliers | % | % de zeros |
|---|---|---|---|---|
| Tmax40_days | 6,66 | 219 | 22,0 | 63,0 |
| pr90pctl_days | 43,72 | 130 | 13,1 | 0,6 |
| landsliderisk_days | 24,45 | 93 | 9,3 | 0,7 |
| malaria_days | 297,73 | 92 | 9,2 | 2,3 |
| Tmax95pctl_days | 52,78 | 58 | 5,8 | 1,1 |
| arbovirus_days | 232,06 | 56 | 5,6 | 7,1 |
| Tmax35_days | 136,30 | 53 | 5,3 | 25,5 |
| heatwave_duration | 22,01 | 41 | 4,1 | 1,1 |

A maior parte dos outliers é **fenômeno real**: cidades desérticas em Tmax40_days e cidades equatoriais em malaria_days. Em Tmax40_days, a regra do IQR é pouco útil porque 63% dos valores são zero. Os valores extremos de heatwave_duration e Tmax95pctl_days (ex.: Ibagué com 365 dias nos dois indicadores) aparecem em climas quase constantes, em que um pequeno aquecimento deixa muitos dias acima do percentil local, e provavelmente são artefatos do método.

##### 7. Expectativa de vida

| Ano | Países | Média | Mediana | DP | Mín | Máx | Amplitude |
|---|---|---|---|---|---|---|---|
| 1960 | 215 | 54,90 | 56,54 | 11,70 | 28,05 | 74,04 | 46,0 |
| 1990 | 217 | 65,30 | 68,44 | 9,88 | 28,63 | 79,44 | 50,8 |
| 2000 | 217 | 67,59 | 70,54 | 9,64 | 44,83 | 82,12 | 37,3 |
| 2010 | 217 | 70,78 | 72,89 | 8,78 | 45,58 | 84,64 | 39,1 |
| 2019 | 217 | 73,03 | 74,17 | 7,97 | 31,53\* | 86,15 | 54,6 |
| 2021 | 217 | 71,80 | 72,28 | 7,71 | 40,28\* | 85,53 | 45,3 |
| 2024 | 203 | 74,13 | 75,10 | 7,04 | 54,64 | 86,50 | 31,9 |

_\* Valor da República Centro-Africana, tratado no pré-processamento._

![Expectativa](figuras/F11_expectativa_trajetoria_distribuicao.png)
_Figura 11 – Trajetória da expectativa de vida (Mundo, Brasil e faixas de renda) e distribuição entre países em 1960 e 2024._

**Interpretação.** Pela linha oficial "World", a expectativa de vida mundial passou de 50,9 anos (1960) para 66,2 (1995), 71,8 (2014) e 73,5 (2024). Houve uma queda visível na pandemia: de 72,9 em 2019 para 71,2 em 2021. O Brasil seguiu o mesmo padrão (75,8 → 73,0 → 76,0). A distribuição entre países se deslocou para a direita e ficou menos dispersa (DP de 11,7 para 7,0), e a diferença entre os grupos de renda alta e baixa caiu de 27,1 anos (1960) para 15,2 (2024). Ainda assim, essa diferença continua muito maior do que qualquer variação atribuível ao clima nos cenários estudados. Na base de treino (139 países, média 1995–2014), a expectativa de vida vai de 46,1 a 81,8 anos, com média de 67,8 e mediana de 71,0.

##### 8. Integração: riscos climáticos × expectativa de vida (139 países)

![Correlação e renda](figuras/F12_correlacao_e_renda.png)
_Figura 12 – Correlação de Spearman entre cada risco e a expectativa de vida (sem tratamento × tratado) e expectativa de vida por faixa de renda._

![Dispersão](figuras/F13_dispersao_riscos_expectativa.png)
_Figura 13 – Expectativa de vida × riscos selecionados, colorida por faixa de renda._

| Risco | ρ (Spearman) com a expectativa de vida |
|---|---|
| malaria_days | −0,42 |
| CDD21 | −0,39 |
| arbovirus_days | −0,38 |
| Tmax35_days | −0,19 |
| heatwave_count | +0,27 |
| Twb31_days | +0,27 (variável inconsistente) |
| drought_days | +0,22 sem tratamento → **+0,04** tratado |

**Interpretação.** Os riscos associados à **saúde por vetores e ao calor persistente** têm associação negativa moderada com a expectativa de vida. Esses riscos, porém, se concentram em países de renda baixa e média-baixa (Figura 13): parte dessa associação é, na verdade, efeito da renda. A **faixa de renda separa muito mais** os países do que qualquer risco climático. As medianas vão de 54,1 anos (renda baixa) a 64,5 (média-baixa), 71,6 (média-alta) e 78,7 (alta), e por região de 54,5 (África Subsaariana) a 78,8 (América do Norte).

Duas correlações positivas não fazem sentido do ponto de vista fisiológico. A de Twb31_days (+0,27) vem dos valores corrompidos no histórico, que atribuem muitos dias de calor úmido a países nórdicos de alta renda. A de drought_days (+0,22) é **artificial** e desaparece quando o −9999 é tratado (ρ = +0,04).

![Efeito do -9999](figuras/F14_efeito_codigo_9999.png)
_Figura 14 – Cidades com −9999 em drought_days e efeito na média por país (tratado × sem tratamento)._

##### Síntese dos principais achados da EDA

- O aquecimento intensifica de forma consistente os riscos de **calor** (mais de 90% das cidades pioram), mas **não** os de vetores: a malária diminui em regiões já quentes.
- A base principal tem **três problemas de qualidade** que afetam o modelo: −9999 em drought_days, Twb31_days corrompido e landsliderisk_days com quebra de método entre o histórico e o futuro.
- A cobertura é balanceada entre cenários, mas **desigual entre países**: 62 países são representados por uma única cidade.
- A base de expectativa de vida exigiu uma recuperação extensa, por perda do separador decimal e colunas deslocadas.
- Entre países, a **renda** explica muito mais a expectativa de vida do que o clima. Entre os riscos, os de vetores são os mais associados à longevidade.

### Pré-processamento dos dados (Sprint 3)

O pré-processamento foi feito no notebook `01_Sprint3_PreProcessamento.ipynb` (Python 3.14, pandas 3.0, scikit-learn 1.9), usando **apenas as duas bases do projeto**: a planilha de riscos climáticos do WRI e a planilha de expectativa de vida do Banco Mundial. O notebook gera as tabelas T19–T29 (`saida_sprint3/tabelas/`), as figuras F15–F19 (`saida_sprint3/figuras/`) e as bases finais descritas no dicionário de dados.

As técnicas foram escolhidas a partir dos problemas encontrados na análise exploratória. Nem todas as técnicas possíveis foram aplicadas, e cada escolha está justificada abaixo.

| Técnica | Aplicada? | Onde |
|---|---|---|
| Tratamento de valores ausentes | Sim | 2.1 |
| Tratamento de outliers | Sim (analisados; mantidos, exceto erros comprovados) | 2.2 |
| Codificação de variáveis categóricas | Sim | 2.3 |
| Normalização e padronização | Sim (padronização z-score) | 2.4 |
| Seleção e transformação de atributos | Sim | 2.5 |

#### 1. Problemas identificados na base de dados

| # | Problema | Base | Evidência | Impacto |
|---|---|---|---|---|
| 1 | Código −9999 usado como valor | Riscos climáticos | 6.764 linhas (1.691 de valor esperado), todas em drought_days, em 241 cidades | 51 países ficariam com média de dias de seca negativa |
| 2 | Riscos inconsistentes entre histórico e futuro | Riscos climáticos | Correlação histórico × +1,5 °C: Twb31_days = −0,46; landsliderisk_days = 0,30. Os demais riscos ficam entre 0,87 e 0,999 (T21) | Não medem a mesma coisa nos cenários |
| 3 | Linhas redundantes | Riscos climáticos | Aba _Nosso Escopo_ repete o histórico; 75% das linhas são probabilidades de excedência | Duplicação de informação |
| 4 | Outliers | Riscos climáticos | 712 valores fora do IQR no histórico; o maior percentual em Tmax40_days (22,0%) (T22) | Em geral fenômenos reais |
| 5 | Assimetria forte | Riscos climáticos | Assimetria de 12,6 em heatwave_duration, 9,9 em Tmax95pctl_days e 4,7 em pr90pctl_days (T27) | Prejudica modelos lineares |
| 6 | Redundância entre riscos de temperatura | Riscos climáticos | Tmax_highest, Tmax35_days, Tmax40_days e CDD21 muito correlacionados (Figura 10) | Multicolinearidade |
| 7 | Escalas muito diferentes | Riscos climáticos | De cerca de 4,5 (heatwave_count) a cerca de 1.100 (CDD21) em média | Prejudica Ridge, KNN e PCA |
| 8 | Vírgula decimal perdida | Expectativa de vida | 15.906 números inteiros (ex.: 64049 em vez de 64,049) e 1.174 números salvos como texto | Valores errados |
| 9 | Colunas deslocadas | Expectativa de vida | 17 linhas com vírgula no nome do país (ex.: "Gambia, The", "Yemen, Rep.") | Países perdidos ou valores trocados |
| 10 | Picos implausíveis | Expectativa de vida | 11 picos isolados; 2 sem explicação histórica (República Centro-Africana: 14,7 anos em 2009 e 31,5 em 2019) (T23) | Distorce a média do período |
| 11 | Nomes de cidade inválidos | Riscos climáticos (_City info_) | 3 casos: loc_id 38 gravado como fórmula "=SUMMEWENN(...", loc_id 412 com caractere perdido e loc_id 415 vazio | Cidades sem nome |
| 12 | Nomes de países diferentes entre as bases | Ambas | 21 correspondências (ex.: _Russia_ → _Russian Federation_); Taiwan sem par | Perda de países na junção |
| 13 | Cobertura desigual | Riscos climáticos | 62 países com uma única cidade; Índia e China somam 347 cidades | O clima do país pode ser o de uma só metrópole |

![Correções na expectativa de vida](saida_sprint3/figuras/F19_expectativa_correcoes.png)
_Figura 15 – Séries de expectativa de vida antes e depois das correções. A linha tracejada mostra os valores apenas com a vírgula recolocada; a linha contínua mostra a série final, com os picos sem explicação histórica tratados._

#### 2. Técnicas aplicadas e justificativas

##### 2.1 Tratamento de valores ausentes

| Situação | Técnica | Justificativa |
|---|---|---|
| −9999 em drought_days | Conversão em **vazio** antes de qualquer média | É código de ausência. Como número, gera médias negativas; trocado por zero, significaria "nenhum dia de seca", o que é falso. |
| Vazios restantes (95 cidades sem drought_days no histórico, 9,5%) | **Imputação pela mediana** (SimpleImputer) dentro do Pipeline do modelo | A mediana é robusta à assimetria. O ajuste é feito só no treino de cada dobra da validação cruzada, sem vazar informação para o teste. |
| Picos sem explicação na expectativa de vida | Conversão em vazio e **interpolação linear** entre os anos vizinhos | São erros isolados, cercados por valores coerentes. Os dois valores da República Centro-Africana passaram de 14,66 para 48,37 (2009) e de 31,53 para 51,45 (2019). |
| Quedas ligadas a crises reais | **Mantidas** | Terremoto de Spitak (Armênia, 1988), invasão de Chipre (1974), terremoto do Haiti (2010), guerras no Líbano (1976 e 1982), genocídio em Ruanda (1994), fome na Somália (2011), guerra do Kosovo (1999) e guerra civil na República Centro-Africana (2014) representam mortalidade real. |
| Nomes de cidade inválidos | Nome recuperado da aba de indicadores | A mesma cidade aparece com o nome correto na aba _Hazard indicators_ (Tampico, Wad Madani, Katodori). |

O que **não** foi feito: excluir as cidades com algum risco vazio. Isso descartaria 241 cidades que têm os outros riscos válidos.

| País | Ano | Valor original | Decisão | Valor final |
|---|---|---|---|---|
| Armenia | 1988 | 52,60 | mantido (terremoto de Spitak) | 52,60 |
| Central African Republic | 2009 | 14,66 | corrigido (interpolado) | 48,37 |
| Central African Republic | 2014 | 40,26 | mantido (guerra civil 2013–2014) | 40,26 |
| Central African Republic | 2019 | 31,53 | corrigido (interpolado) | 51,45 |
| Cyprus | 1974 | 54,55 | mantido (invasão de Chipre) | 54,55 |
| Haiti | 2010 | 45,58 | mantido (terremoto do Haiti) | 45,58 |
| Lebanon | 1976 | 36,44 | mantido (guerra civil) | 36,44 |
| Lebanon | 1982 | 47,19 | mantido (guerra do Líbano) | 47,19 |
| Rwanda | 1994 | 12,16 | mantido (genocídio) | 12,16 |
| Somalia | 2011 | 32,45 | mantido (fome) | 32,45 |
| Kosovo | 1999 | 58,26 | mantido (guerra do Kosovo) | 58,26 |

_Tabela 1 – Picos isolados na expectativa de vida e decisão tomada (`saida_sprint3/tabelas/T23_picos_expectativa.csv`)._

A queda da República Centro-Africana em 2022 não foi detectada pela regra, porque os anos vizinhos também variam bastante. Ela fica fora do período usado no modelo (1995–2014) e não afeta a variável-alvo.

**Efeito do tratamento do −9999.** A correlação de Spearman entre dias de seca e expectativa de vida caiu de **+0,22** (sem tratamento) para **+0,04** (tratado), e os 51 países com média negativa deixaram de existir (T25). A associação positiva que aparecia na Sprint 2 era um artefato do código de ausência.

##### 2.2 Tratamento de outliers

Os outliers foram identificados pela regra do IQR, com limites em Q1 − 1,5·IQR e Q3 + 1,5·IQR, calculados por risco no período histórico.

| Risco | Q1 | Mediana | Q3 | Limite superior | Outliers | % outliers | % zeros | Assimetria |
|---|---|---|---|---|---|---|---|---|
| Tmax40_days | 0,00 | 0,00 | 2,66 | 6,66 | 219 | 21,99 | 62,95 | 3,94 |
| pr90pctl_days | 35,48 | 37,02 | 38,78 | 43,72 | 130 | 13,05 | 0,60 | 4,74 |
| malaria_days | 52,65 | 77,56 | 150,68 | 297,73 | 92 | 9,24 | 2,31 | 1,11 |
| Tmax95pctl_days | 33,59 | 37,58 | 41,27 | 52,78 | 58 | 5,82 | 1,10 | 9,78 |
| arbovirus_days | 12,60 | 45,97 | 100,39 | 232,06 | 56 | 5,62 | 7,13 | 1,54 |
| Tmax35_days | 0,00 | 6,50 | 54,52 | 136,30 | 53 | 5,32 | 25,50 | 1,85 |
| heatwave_duration | 9,64 | 11,79 | 14,59 | 22,01 | 41 | 4,12 | 1,10 | 12,65 |
| pr_highest | 27,24 | 39,01 | 51,38 | 87,60 | 30 | 3,01 | 0,40 | 0,91 |
| heatwave_count | 3,87 | 4,59 | 5,22 | 7,25 | 27 | 2,71 | 1,10 | −0,52 |
| Tmax_highest | 32,94 | 36,05 | 39,73 | 49,90 | 6 | 0,60 | 0,00 | 0,11 |
| CDD21 | 311,18 | 949,96 | 1.856,45 | 4.174,34 | 0 | 0,00 | 1,31 | 0,31 |
| drought_days | 76,73 | 115,10 | 152,89 | 267,13 | 0 | 0,00 | 0,00 | 0,00 |

_Tabela 2 – Outliers por risco no histórico (`saida_sprint3/tabelas/T22_outliers_iqr.csv`)._

![Outliers](saida_sprint3/figuras/F15_outliers_iqr.png)
_Figura 16 – Outliers por risco no período histórico, em escala robusta ((valor − mediana) / IQR)._

**Decisão: manter os outliers.** Na maior parte dos casos eles representam fenômenos reais: cidades desérticas em Tmax40_days, cidades equatoriais em malaria_days, cidades litorâneas com clima quase constante em heatwave_duration. São justamente as cidades mais expostas, que interessam ao projeto. Excluí-las ou limitá-las (winsorização) tiraria do modelo a informação que ele precisa aprender. Apenas erros comprovados foram tratados (−9999 e picos da expectativa de vida). O peso dos valores extremos foi reduzido de outra forma, pela transformação logarítmica (2.5).

##### 2.3 Codificação de variáveis categóricas

| Variável | Tipo | Técnica | Justificativa |
|---|---|---|---|
| Faixa de renda | Ordinal (4 níveis) | **Ordinal** (0 a 3) e **one-hot** | O ordinal preserva a ordem entre as faixas; o one-hot não supõe distâncias iguais entre elas. As duas versões ficam disponíveis na base. |
| Região | Nominal (7 níveis) | **One-hot** | Não há ordem natural entre regiões. |
| Cenário | Ordinal | **Aquecimento em °C** (0,7; 1,5; 2,0; 3,0) | Permite tratar o cenário como número. O período histórico corresponde a cerca de 0,7 °C acima do pré-industrial. |
| País e cidade | Identificadores | **Não codificados** | Gerariam 139 ou 991 colunas para poucas linhas. São usados como chave de ligação (ISO-3 e loc_id). |

| Faixa de renda | renda_ordinal | renda_Low income | renda_Lower middle income | renda_Upper middle income | renda_High income | Países |
|---|---|---|---|---|---|---|
| Low income | 0 | 1 | 0 | 0 | 0 | 26 |
| Lower middle income | 1 | 0 | 1 | 0 | 0 | 39 |
| Upper middle income | 2 | 0 | 0 | 1 | 0 | 35 |
| High income | 3 | 0 | 0 | 0 | 1 | 39 |

_Tabela 3 – Codificação da faixa de renda (`saida_sprint3/tabelas/T26_codificacao_renda.csv`)._

##### 2.4 Normalização e padronização

- Foi usada a **padronização z-score** (StandardScaler), que deixa cada variável com média 0 e desvio-padrão 1. Ela é necessária para modelos que dependem da escala, como Ridge, KNN e PCA. Sem ela, CDD21 (na casa dos milhares) dominaria variáveis como heatwave_count (na casa das unidades).
- A **normalização min-max não foi usada**, porque é muito sensível a outliers, e decidimos mantê-los.
- Nos modelos, o padronizador é ajustado **apenas nos dados de treino** de cada dobra da validação cruzada, dentro do Pipeline. A tabela abaixo mostra o efeito aplicado à base histórica inteira, apenas para ilustrar.

| Variável (após log e índice) | Média antes | Desvio antes | Mínimo antes | Máximo antes | Média depois | Desvio depois |
|---|---|---|---|---|---|---|
| Tmax95pctl_days (log) | 3,623 | 0,428 | 0,000 | 5,903 | 0,0 | 1,0 |
| arbovirus_days (log) | 3,473 | 1,593 | 0,000 | 5,855 | 0,0 | 1,0 |
| drought_days | 114,930 | 47,107 | 17,723 | 265,098 | 0,0 | 1,0 |
| heatwave_count | 4,535 | 1,120 | 0,000 | 9,429 | 0,0 | 1,0 |
| heatwave_duration (log) | 2,557 | 0,474 | 0,000 | 5,903 | 0,0 | 1,0 |
| malaria_days (log) | 4,238 | 1,268 | 0,000 | 5,903 | 0,0 | 1,0 |
| pr90pctl_days (log) | 3,650 | 0,347 | 0,000 | 4,966 | 0,0 | 1,0 |
| pr_highest | 40,962 | 19,044 | 0,000 | 135,676 | 0,0 | 1,0 |
| indice_calor | 0,000 | 0,873 | −1,459 | 3,671 | 0,0 | 1,0 |

_Tabela 4 – Efeito da padronização (`saida_sprint3/tabelas/T28_padronizacao.csv`)._

![Padronização](saida_sprint3/figuras/F18_padronizacao.png)
_Figura 17 – Variáveis antes (escalas muito diferentes, eixo em escala logarítmica) e depois do índice de calor, do log e da padronização._

##### 2.5 Seleção e transformação de atributos

**Atributos removidos**

- **Twb31_days e landsliderisk_days**, por inconsistência entre o histórico e os cenários futuros.
- **Linhas de probabilidade de excedência** (exceedanceprob), que repetem a informação do valor esperado.
- **Aba _Nosso Escopo_**, cópia do cenário histórico.
- **Coluna _Média_ da planilha de expectativa de vida**, uma fórmula com erro; a média é recalculada no notebook.

| Risco | Correlação histórico × +1,5 °C | Mediana da diferença absoluta | Decisão |
|---|---|---|---|
| Twb31_days | −0,463 | 199,30 | remover |
| landsliderisk_days | 0,304 | 16,63 | remover |
| heatwave_count | 0,870 | 0,42 | manter |
| heatwave_duration | 0,926 | 1,29 | manter |
| Tmax95pctl_days | 0,929 | 3,63 | manter |
| drought_days | 0,966 | 8,75 | manter |
| pr90pctl_days | 0,977 | 0,96 | manter |
| pr_highest | 0,981 | 1,40 | manter |
| arbovirus_days | 0,993 | 2,50 | manter |
| Tmax40_days | 0,994 | 0,00 | manter |
| malaria_days | 0,997 | 2,88 | manter |
| Tmax35_days | 0,998 | 0,86 | manter |
| Tmax_highest | 0,998 | 0,20 | manter |
| CDD21 | 0,999 | 39,70 | manter |

_Tabela 5 – Consistência de cada risco entre o histórico e o cenário de 1,5 °C (`saida_sprint3/tabelas/T21_consistencia_historico_futuro.csv`)._

**Índice de calor.** Tmax_highest, Tmax35_days, Tmax40_days e CDD21 medem quase a mesma coisa. Eles foram substituídos por um único **índice de calor**, a média dos seus z-scores. A média e o desvio usados como referência são os do período histórico, para que o índice tenha a mesma escala em todos os cenários: um valor maior em +3,0 °C significa, de fato, mais calor.

**Transformação logarítmica.** Os riscos de contagem com assimetria maior que 1 receberam a transformação log1p, log(1 + x), que aceita valores iguais a zero. A base tratada guarda os valores originais, e o log é aplicado na leitura pelos modelos.

| Variável | Assimetria antes | Assimetria depois | Transformação |
|---|---|---|---|
| Tmax95pctl_days | 9,88 | −4,92 | log1p |
| arbovirus_days | 1,56 | −0,84 | log1p |
| heatwave_duration | 12,64 | 0,25 | log1p |
| malaria_days | 1,11 | −1,42 | log1p |
| pr90pctl_days | 4,73 | −6,49 | log1p |
| drought_days | −0,01 | −0,01 | — |
| heatwave_count | −0,44 | −0,44 | — |
| pr_highest | 0,90 | 0,90 | — |
| indice_calor | 1,52 | 1,52 | — |

_Tabela 6 – Assimetria antes e depois da transformação (`saida_sprint3/tabelas/T27_transformacoes.csv`)._

Em Tmax95pctl_days e pr90pctl_days o log inverteu o sentido da assimetria. Isso acontece porque quase todas as cidades ficam numa faixa estreita (perto de 37 dias) e poucas têm valor zero, que o log afasta muito. Para essas duas variáveis, os modelos de árvore são pouco afetados, e no modelo linear a padronização limita o efeito.

![Correlação antes e depois](saida_sprint3/figuras/F16_correlacao_antes_depois.png)
_Figura 18 – Correlação de Spearman entre os riscos: à esquerda, os 12 riscos mantidos; à direita, as 9 variáveis finais, depois do índice de calor e do log._

![Transformação log](saida_sprint3/figuras/F17_transformacao_log.png)
_Figura 19 – Distribuição de heatwave_duration antes (assimetria 12,6) e depois da transformação log1p (assimetria 0,3)._

**Agregação cidade → país.** Para os modelos por país, os riscos das cidades foram resumidos pela **média ponderada pela população de 2020**, para que cada cidade pese conforme o número de pessoas expostas. A média simples foi calculada apenas para comparação. A diferença entre as duas é relevante: em Tmax35_days, 44 países mudam mais de 10%; em arbovirus_days, 42; em CDD21, 33 (`saida_sprint3/tabelas/T24_ponderacao_populacao.csv`).

**Ligação entre as bases.** Os nomes de países da base de clima foram convertidos para o padrão do Banco Mundial, e as bases foram ligadas pelo **código ISO-3**. Só Taiwan ficou sem correspondência. A capital de cada país também foi identificada na base de clima: 130 dos 140 países têm a capital entre as cidades da base. Os 10 países sem capital são Austrália, Bolívia, Brasil, Gâmbia, Nova Zelândia, Paquistão, Filipinas, Sudão do Sul, Suíça e Taiwan.

#### 3. Resultados após o pré-processamento

| Item | Antes | Depois | Tratamento |
|---|---|---|---|
| Linhas da base de clima | 669.312 | 167.328 | Só valor esperado; aba _Nosso Escopo_ ignorada |
| Riscos climáticos | 14 | 9 | 2 inconsistentes removidos; 4 de temperatura viram o índice de calor |
| Valores −9999 (valor esperado) | 1.691 | 0 | Convertidos em vazio |
| Países com seca média negativa | 51 | 0 | Efeito do tratamento do −9999 |
| Linhas deslocadas (expectativa de vida) | 17 | 0 | Nome remontado e valores realinhados |
| Números sem vírgula decimal | 15.906 | 0 | Vírgula recolocada |
| Picos implausíveis | 11 | 9 | 2 corrigidos; 9 mantidos por serem crises reais |
| Nomes de cidade inválidos | 3 | 0 | Recuperados da aba de indicadores |
| Países nas duas bases | 140 | 139 | Taiwan sem correspondência |

_Tabela 7 – Resumo antes e depois do pré-processamento (`saida_sprint3/tabelas/T29_resumo_antes_depois.csv`)._

A base final tem **991 cidades e 139 países**, nos 4 cenários, com **9 variáveis climáticas** para os modelos: Tmax95pctl_days, arbovirus_days, drought_days, heatwave_count, heatwave_duration, malaria_days, pr90pctl_days, pr_highest e indice_calor. A base por cidade tem um único risco com vazios, drought_days (entre 92 e 98 cidades por cenário), que é imputado dentro do Pipeline dos modelos.

### Indução de modelos

#### Modelo-teste (Sprint 2)

O modelo-teste foi desenvolvido no Jupyter Notebook com scikit-learn 1.6.1 e pandas 2.3.1 e, em seguida, aplicado no KNIME. O problema é de **regressão**: prever a expectativa de vida média de 1995–2014 de cada país. Depois, o modelo treinado é aplicado às variáveis climáticas de 1,5 °C, 2,0 °C e 3,0 °C, com as demais variáveis congeladas, para estimar a variação (Δ) atribuível ao clima.

Com apenas 139 países, não se separou um conjunto de teste fixo. Foi usada **validação cruzada repetida** (RepeatedKFold, 5 partes × 3 repetições, semente 42): cada modelo é treinado em 80% dos países e avaliado nos outros 20%, 15 vezes. Cada modelo é um Pipeline (imputar pela mediana → padronizar → modelo), para que a mesma preparação seja aplicada no treino, na validação e no KNIME.

```python
def pipe(modelo):
    # mesma preparação no treino, na validação e no KNIME
    return Pipeline([("imputar", SimpleImputer(strategy="median")),
                     ("escala", StandardScaler()),
                     ("modelo", modelo)])

MODELOS = {
    "Referência (média)": pipe(DummyRegressor()),
    "Ridge (linear)":     pipe(Ridge(alpha=3.0)),
    "Random Forest":      pipe(RandomForestRegressor(n_estimators=400, max_depth=6,
                                                     min_samples_leaf=3, random_state=42)),
    "Gradient Boosting":  pipe(GradientBoostingRegressor(n_estimators=300, learning_rate=0.05,
                                                         max_depth=2, subsample=0.8, random_state=42)),
}
cv = RepeatedKFold(n_splits=5, n_repeats=3, random_state=42)   # 15 avaliações
```

**Random Forest (regressão).** A EDA mostrou relações não lineares (ex.: malaria_days bimodal), assimetria forte e outliers reais. Árvores lidam bem com isso sem exigir transformações e capturam interações. Parâmetros: 400 árvores, profundidade máxima 6 e no mínimo 3 países por folha, para evitar sobreajuste em uma base pequena.

**Ridge (regressão linear regularizada).** É simples, interpretável e estável para poucas observações. A regularização L2 (alpha = 3,0) reduz o efeito da multicolinearidade entre os indicadores de temperatura. Se os dois modelos têm desempenho parecido, o linear é preferível, porque é mais fácil de explicar e projeta de forma mais suave.

**Fluxo no KNIME:** CSV Reader (base_cenarios.csv) → Python Script (carrega modelo_expectativa.pkl e gera expectativa_prevista e delta_vs_historico) → Pivot / Row Filter → GroupBy → Bar Chart e Excel Writer.

#### Testes intermediários (entre a Sprint 2 e a Sprint 3)

Depois do modelo-teste, a equipe fez uma análise crítica dos resultados e rodou três variações antes do pré-processamento definitivo. Elas ainda usam a base sem as correções da Sprint 3 (com o −9999 em drought_days e com Twb31_days e landsliderisk_days), mas foram importantes para orientar as decisões seguintes.

| Variação | Pasta | O que mudou em relação ao modelo-teste |
|---|---|---|
| **v2** | `Projeto_Clima_v2` | Diagnóstico de cobertura entre cenários (painel balanceado); Ridge escolhido em caso de empate técnico (diferença de MAE menor que 0,25 ano); importância das variáveis calculada fora da amostra; lista dos países com maiores erros; intervalo de incerteza por bootstrap (100 repetições); exportação de uma tabela com uma coluna por cenário. |
| **Capitais** | `Projeto_Clima_Capitais` | Usa só o clima da capital de cada país (128 capitais encontradas na base), com as mesmas variáveis de controle. A expectativa de vida subnacional do Global Data Lab não foi incluída, então o alvo continuou sendo a média nacional. |
| **v2 com PIB** | `Projeto_Clima_v2_com_PIB` | Mesmo código da v2. Na primeira execução, o download do PIB per capita pela API do Banco Mundial falhou por tempo de conexão, e o modelo rodou com 21 variáveis. Os quatro indicadores foram salvos na pasta `dados_complementares/` e o notebook passou a lê-los localmente, com 22 variáveis. O fluxo do KNIME também foi corrigido. |

**Correção do fluxo no KNIME.** Na primeira versão, o arquivo `previsoes_knime.xlsx` saía com uma única coluna, a média dos quatro cenários, o que impedia comparar o histórico com o aquecimento. O nó Pivot já estava configurado corretamente, mas o Excel Writer estava ligado à segunda saída do Pivot (_Group totals_), e não à primeira (_Pivot table_). Com a ligação corrigida, o arquivo passou a ter 139 países e uma coluna de expectativa prevista para cada cenário.

**Painel balanceado.** Uma hipótese levantada na análise crítica era que o histórico e os cenários futuros tivessem cidades ou modelos climáticos diferentes. O diagnóstico da v2 mostrou cobertura idêntica nos quatro cenários (996 cidades, 140 países, 9 modelos e 41.832 linhas cada), descartando essa hipótese. A mesma checagem mostrou que a diferença mediana entre o histórico e +1,5 °C era de 245 dias em Twb31_days, contra menos de 40 nos demais riscos, o que confirmou a inconsistência dessa variável.

#### Modelo apenas com riscos climáticos (Sprint 3)

O modelo-teste dependia de indicadores socioeconômicos baixados da API do Banco Mundial e foi treinado antes do pré-processamento. Para medir quanto os riscos climáticos, sozinhos, se relacionam com a expectativa de vida, foi construído um segundo modelo no notebook `02_Modelo_So_Riscos_Climaticos.ipynb`, que lê a base tratada e não usa nenhuma fonte externa.

**Recortes.** O modelo foi testado em três unidades de análise:

| Recorte | Linhas de treino | Clima | Expectativa de vida (alvo) |
|---|---|---|---|
| País | 139 | Média das cidades, ponderada pela população | Média nacional de 1995–2014 |
| Capitais | 130 | Clima da capital | Média nacional de 1995–2014 |
| Cidades | 991 | Clima de cada cidade | Média nacional do país da cidade |

**Versões.** Em cada recorte foram treinadas duas versões:

- **V1 – Só riscos:** apenas as 9 variáveis climáticas.
- **V2 – Riscos + renda:** acrescenta as colunas one-hot da faixa de renda, que já existe na aba _City info_. Serve só para comparação e mostra quanto do "efeito do clima" é, na verdade, efeito da riqueza.

**Algoritmos.** Referência (média), Ridge (alpha = 3,0), Random Forest (300 árvores, profundidade máxima 6, mínimo de 3 observações por folha) e um Gradient Boosting com **restrição monotônica** (HistGradientBoostingRegressor), que impede o modelo de aprender que mais risco climático aumenta a expectativa de vida. Esse último testa se o efeito estranho da malária, observado na Sprint 2, persiste quando o modelo é obrigado a seguir a direção esperada.

**Validação.** Nos recortes por país e por capitais, validação cruzada repetida (5 partes × 3 repetições). No recorte por cidades, a divisão é feita **por país**: todas as cidades de um mesmo país ficam juntas no treino ou no teste. Sem isso, o modelo aprenderia a expectativa de vida de um país pelas cidades vizinhas do mesmo país e o resultado ficaria otimista demais.

**Escolha do modelo.** Em cada recorte e versão, vence o modelo de menor erro médio (MAE). Se o Ridge ficar a menos de 0,25 ano do melhor, ele é escolhido, por ser mais simples e projetar de forma mais suave.

**Projeção e incerteza.** O modelo escolhido é treinado no histórico e aplicado aos cenários de +1,5 °C, +2,0 °C e +3,0 °C (na V2, a faixa de renda fica congelada). Para medir a incerteza, o treino é repetido 30 vezes com reamostragem (bootstrap; no recorte por cidades, reamostrando países inteiros). O intervalo de 90% vai do percentil 5 ao 95 da variação prevista. Quando o intervalo inclui o zero, a variação não é considerada confiável.

#### Testes de diagnóstico e modelo final (Sprint 3)

Os resultados do modelo só com riscos levantaram três dúvidas: por que a África Subsaariana aparece ganhando expectativa de vida com o aquecimento, quanto do efeito do clima é, na verdade, efeito da renda ou da região, e qual projeção apresentar, já que o sinal da variação mudava conforme o algoritmo. Para respondê-las, foram feitos quatro testes e um modelo final, todos sobre a base tratada da Sprint 3 e sem fontes externas.

| Notebook | Teste | Pergunta | Como |
|---|---|---|---|
| `03_Teste_M4_Malaria.ipynb` | M4 | O ganho previsto para a África Subsaariana vem da malária? | Cinco versões do modelo só com riscos: A – original; B – sem malaria_days e arbovirus_days; C – com restrição monotônica; D – com os vetores mantidos no valor do histórico nos cenários futuros; E – com as ondas de calor mantidas no valor do histórico. As diferenças A − D e A − E medem a contribuição de cada grupo de variáveis |
| `04_Teste_T1_Clima_Alem_da_Renda.ipynb` | T1 | O clima explica algo além da renda? | Retira da expectativa de vida a parte explicada pela faixa de renda e mede quanto o clima explica do que sobra (resíduo); teste de permutação; correlações calculadas só entre países da mesma faixa de renda |
| `05_Teste_T2_Validacao_por_Regiao.ipynb` | T2 | O modelo funciona numa região que nunca viu? | Validação em que cada uma das 7 regiões fica de fora do treino e é prevista pelo modelo treinado nas outras 6; classificador que tenta identificar a região só pelos riscos climáticos |
| `06_Teste_T7_Vulnerabilidade_Clima_Renda.ipynb` | T7 | O mesmo risco pesa mais nos países pobres? | Modelo linear com a faixa de renda, quatro riscos (malária, arboviroses, índice de calor e chuva intensa) e a interação de cada risco com a vulnerabilidade do país (1 na renda baixa, 0 na alta), com e sem restrição de sinal |
| `07_Modelo_Final_Consolidado.ipynb` | Final | Sem as variáveis com sinal invertido, os modelos concordam no sinal da projeção? | Remove heatwave_count, heatwave_duration e Tmax95pctl_days e compara quatro algoritmos com as 6 variáveis restantes, mais dois modelos de referência com as 9 variáveis anteriores |

**Relações com sinal invertido.** Uma relação está com o sinal invertido quando mais risco climático aparece associado a mais anos de vida. Isso não faz sentido como efeito do clima e indica que a variável está carregando outra informação, como a riqueza ou a região. As ondas de calor e os dias acima do percentil 95 local são o caso principal: como são medidos em relação ao clima de cada lugar, aparecem mais em países temperados, que também são, em geral, mais ricos.

**Restrição de sinal.** Para impedir que os modelos usem essas relações, três algoritmos foram ajustados com a regra "nenhum risco climático pode aumentar a expectativa de vida": Random Forest e Gradient Boosting com restrição monotônica e um Ridge com restrição de sinal nos coeficientes, implementado com mínimos quadrados com limites (`scipy.optimize.lsq_linear`). A faixa de renda fica livre.

**Incerteza.** Nos notebooks 05 a 07, o valor central das projeções é a mediana das reamostragens do bootstrap e o intervalo vai do percentil 5 ao 95, o que garante que o valor central fique dentro do intervalo. Nos testes M4 e T1, ainda calculados com o modelo treinado em todos os dados, algumas estimativas ficaram fora do próprio intervalo, e esses casos são indicados no texto.

**Escolha do modelo final.** No recorte por país e na versão com renda, vence o modelo restrito de menor erro médio; se o Ridge com sinais estiver a menos de 0,25 ano do melhor, ele é escolhido, por ser mais simples e mais fácil de interpretar. A renda entra na versão final porque é o principal fator de confusão entre clima e riqueza e fica congelada nos cenários.

### Resultados

#### Resultados do modelo-teste (Sprint 2)

| Variáveis | Modelo | R² | MAE (anos) |
|---|---|---|---|
| Só clima | Referência (média) | −0,063 | 8,19 |
| Só clima | Ridge | 0,038 | 7,22 |
| Só clima | Random Forest | 0,337 | 6,19 |
| Só clima | Gradient Boosting | 0,350 | 5,94 |
| Clima + socioeconômico | Ridge | 0,800 | 3,09 |
| Clima + socioeconômico | **Random Forest** | **0,804** | **2,95** |
| Clima + socioeconômico | Gradient Boosting | 0,789 | 3,18 |

O Random Forest com clima + socioeconômico teve o menor erro. As variáveis socioeconômicas elevaram o R² de 0,35 para 0,80 e reduziram o erro pela metade. A variável mais importante foi o acesso à água potável (aumento de 5,34 anos no erro quando embaralhada), seguida do log do PIB per capita (1,66); o clima respondeu por cerca de 13% da importância total. Os Δ regionais projetados (de −0,67 a +1,46 ano) ficaram menores que o erro do modelo, e alguns mudaram de sinal entre cenários. Esse modelo foi treinado antes do pré-processamento, com drought_days contaminado por −9999 e com Twb31_days, e serve apenas como referência histórica.

#### Resultados dos testes intermediários

| Variação | Variáveis | Modelo escolhido | R² | MAE (anos) | Melhor R² só com clima |
|---|---|---|---|---|---|
| Modelo-teste (v1) | 14 riscos + 4 socioeconômicas + renda (22) | Random Forest | 0,804 | 2,95 | 0,350 |
| v2 sem PIB | 14 riscos + 3 socioeconômicas + renda (21) | Ridge (empate técnico com Random Forest: 3,16 × 3,15) | 0,796 | 3,16 | 0,350 |
| Capitais | 14 riscos da capital + renda | Ridge | 0,71 | 3,9 | 0,25 |
| v2 com PIB | 14 riscos + 4 socioeconômicas + renda (22) | Ridge (empate técnico com Random Forest: 3,09 × 2,95) | 0,800 | 3,09 | 0,350 |

_Tabela 8 – Comparação das variações rodadas entre a Sprint 2 e a Sprint 3 (validação cruzada 5 × 3)._

Os três testes repetem o padrão do modelo-teste: o clima, sozinho, explica no máximo 35% das diferenças entre países, e as variáveis socioeconômicas levam o R² para perto de 0,80. A inclusão do PIB quase não mudou o resultado (R² de 0,796 para 0,800), porque o acesso à água potável e a faixa de renda já carregam boa parte dessa informação. No recorte por capitais, o R² caiu para 0,71, e nenhum cenário teve variação confiável.

**Importância das variáveis na v2 com PIB.** Calculada fora da amostra, a importância somada ficou em 3,06 anos para as variáveis socioeconômicas, 2,50 para os 14 riscos climáticos e 0,61 para a faixa de renda. As variáveis mais importantes foram acesso à água potável, log do PIB per capita, malaria_days, Tmax95pctl_days, Tmax35_days e CDD21. O peso do clima é maior do que o estimado no modelo-teste (cerca de 13%), em que a importância havia sido calculada nos próprios dados de treino.

**Países com maiores erros (v2 com PIB).** Os maiores erros estão concentrados na África Subsaariana: Zimbábue (previsto 63,0 × real 49,3), África do Sul (71,1 × 58,3), Sudão do Sul, Nigéria e Serra Leoa, todos com a expectativa de vida superestimada. São países em que epidemias, em especial de HIV/aids, reduziram a expectativa de vida em 1995–2014 por razões que nem o clima nem a renda capturam. Equador e Sudão aparecem com a expectativa subestimada.

| Região | +1,5 °C | +2,0 °C | +3,0 °C |
|---|---|---|---|
| East Asia & Pacific | **+1,46** (0,26 a 2,82) | **+1,63** (0,17 a 3,15) | +2,09 (−0,57 a 4,01) |
| Europe & Central Asia | **+0,95** (0,10 a 1,89) | **+0,91** (0,05 a 1,95) | +0,77 (−0,19 a 1,90) |
| Latin America & Caribbean | −0,58 (−2,10 a 0,87) | −0,40 (−1,86 a 1,27) | −0,12 (−2,30 a 2,02) |
| Middle East & North Africa | +0,47 (−0,52 a 1,59) | +0,51 (−0,56 a 1,61) | +0,47 (−1,19 a 2,32) |
| North America | −0,33 (−1,68 a 1,11) | −0,32 (−1,73 a 1,06) | −0,41 (−1,81 a 1,01) |
| South Asia | +0,96 (−0,44 a 2,44) | +1,15 (−0,34 a 2,65) | +1,53 (−0,91 a 3,58) |
| Sub-Saharan Africa | +1,16 (−0,36 a 2,90) | +1,38 (−0,28 a 3,17) | +1,61 (−1,25 a 4,27) |

_Tabela 9 – Variação média prevista por região na v2 com PIB, em anos, com o intervalo de 90% do bootstrap. Em negrito, os casos em que o intervalo não inclui o zero._

Com a troca do Random Forest pelo Ridge, o padrão regional mudou: no modelo-teste, a África Subsaariana tinha o maior ganho e o Leste Asiático uma perda; na v2, o Leste Asiático passa a ter o maior ganho. Essa instabilidade, junto com o fato de que apenas 4 das 21 combinações de região e cenário têm intervalo que não inclui o zero, mostra que as projeções desses modelos não podem ser lidas como efeito do clima. Os dois modelos ainda carregavam os erros de dados corrigidos na Sprint 3.

#### Resultados do modelo apenas com riscos climáticos (Sprint 3)

| Recorte | Modelo | V1 – Só riscos: R² | V1: MAE (anos) | V2 – Riscos + renda: R² | V2: MAE (anos) |
|---|---|---|---|---|---|
| País | Referência (média) | −0,043 | 8,17 | −0,043 | 8,17 |
| País | Ridge | −0,054 | 7,62 | 0,696 | 3,96 |
| País | Random Forest | **0,338** | **6,31** | 0,711 | 3,81 |
| País | GB monotônico | 0,200 | 6,68 | 0,688 | 3,96 |
| Capitais | Referência (média) | −0,044 | 8,14 | −0,044 | 8,14 |
| Capitais | Ridge | −0,099 | 7,53 | 0,686 | 3,97 |
| Capitais | Random Forest | **0,253** | **6,55** | 0,698 | 3,88 |
| Capitais | GB monotônico | 0,131 | 6,98 | 0,668 | 4,12 |
| Cidades | Referência (média) | −0,199 | 6,54 | −0,199 | 6,54 |
| Cidades | Ridge | −0,060 | 5,99 | **0,546** | **3,66** |
| Cidades | Random Forest | **0,074** | **5,44** | 0,433 | 3,92 |
| Cidades | GB monotônico | −0,037 | 5,60 | 0,422 | 3,93 |

_Tabela 10 – Validação cruzada dos modelos (`saida_so_riscos/validacao.csv`). Em negrito, o melhor modelo de cada recorte na versão só com riscos e, no recorte por cidades, também na versão com renda._

| Recorte | V1 – Só riscos | V2 – Riscos + renda | Ganho da renda (R²) | Modelo escolhido (V1 / V2) |
|---|---|---|---|---|
| País | 0,338 | 0,711 | +0,373 | Random Forest / Ridge |
| Capitais | 0,253 | 0,698 | +0,445 | Random Forest / Ridge |
| Cidades | 0,074 | 0,546 | +0,472 | Random Forest / Ridge |

_Tabela 11 – Melhor R² por recorte e ganho ao incluir a faixa de renda (`saida_so_riscos/melhor_r2_por_recorte.csv`)._

![R² por recorte](saida_so_riscos/G1_r2_por_recorte.png)
_Figura 20 – Melhor R² por recorte: só riscos × riscos + renda._

**Leitura.** R² é a parte das diferenças de expectativa de vida que o modelo explica (de 0 a 1); MAE é o erro médio, em anos.

- **O clima sozinho explica pouco, e de forma não linear.** O melhor resultado é o do recorte por país (R² = 0,34; erro médio de 6,3 anos, contra 8,2 do modelo de referência). O Ridge não supera a média em nenhum recorte da versão só com riscos; apenas o Random Forest, que capta relações não lineares, consegue algum resultado.
- **Recortes menores não melhoraram o resultado.** O R² cai do país (0,34) para as capitais (0,25) e para as cidades (0,07). No recorte por cidades isso era esperado: todas as cidades de um país recebem a mesma expectativa de vida nacional, e a validação por país impede que o modelo aproveite essa repetição.
- **A faixa de renda acrescenta de 0,37 a 0,47 ao R²**, um ganho maior do que tudo que os riscos climáticos explicam. Esse resultado é coerente com a Sprint 2 e indica que boa parte da relação entre clima e expectativa de vida reflete diferenças de riqueza entre os países.
- **A restrição monotônica piorou o desempenho** (R² de 0,34 para 0,20 no recorte por país). Parte do que o modelo sem restrição aprende vem de relações em que mais risco aparece associado a mais anos de vida, o que não faz sentido como efeito direto do clima.

#### Importância e direção das variáveis

| Variável | País | Capitais | Cidades |
|---|---|---|---|
| malaria_days | 0,769 | 0,539 | 0,449 |
| arbovirus_days | 0,718 | 0,776 | 0,359 |
| Tmax95pctl_days | 0,571 | 0,400 | 0,252 |
| pr90pctl_days | 0,350 | 0,431 | 0,196 |
| pr_highest | 0,221 | 0,046 | 0,050 |
| drought_days | 0,204 | 0,029 | 0,016 |
| heatwave_count | 0,190 | 0,122 | 0,027 |
| indice_calor | 0,153 | 0,006 | 0,625 |
| heatwave_duration | 0,137 | 0,074 | 0,018 |

_Tabela 12 – Importância por permutação, fora da amostra: aumento do erro médio, em anos, quando a variável é embaralhada (`saida_so_riscos/importancia_so_riscos.csv`)._

![Importância e direção](saida_so_riscos/G2_importancia_e_direcao.png)
_Figura 21 – À esquerda, importância de cada variável climática por recorte; à direita, direção do efeito pelos coeficientes do Ridge (negativo = mais risco, menos anos de vida)._

Os riscos ligados a **vetores de doenças** (malária e arboviroses) são os mais importantes nos recortes por país e por capitais, seguidos dos dias de calor acima do percentil 95 local e dos dias de chuva intensa. No recorte por cidades, o índice de calor ganha peso.

A direção dos efeitos confirma que o modelo mistura clima e riqueza. O índice de calor, os dias acima do percentil 95, a malária e a chuva intensa têm coeficiente **negativo** (mais risco, menos anos de vida), como esperado. Já as ondas de calor (quantidade e duração) têm coeficiente **positivo** e alto. Isso não significa que ondas de calor aumentem a expectativa de vida: elas são definidas em relação ao clima local e são mais frequentes em países temperados, que também são, em geral, mais ricos.

#### Projeção nos cenários de aquecimento

| Recorte | Versão | Cenário | Δ médio (anos) | IC 90% | Confiável? |
|---|---|---|---|---|---|
| País | Só riscos | +1,5 °C | 0,00 | −0,33 a 0,61 | não |
| País | Só riscos | +2,0 °C | +0,01 | −0,62 a 1,18 | não |
| País | Só riscos | +3,0 °C | +0,21 | −0,89 a 1,70 | não |
| País | Riscos + renda | +1,5 °C | +0,27 | −0,10 a 0,79 | não |
| País | Riscos + renda | +2,0 °C | +0,72 | −0,13 a 1,83 | não |
| País | Riscos + renda | +3,0 °C | +1,75 | 0,08 a 3,90 | sim |
| Capitais | Só riscos | +1,5 °C | −0,10 | −1,09 a 0,66 | não |
| Capitais | Só riscos | +2,0 °C | −0,10 | −2,01 a 1,20 | não |
| Capitais | Só riscos | +3,0 °C | −0,08 | −2,51 a 1,32 | não |
| Capitais | Riscos + renda | +1,5 °C | +0,21 | −0,10 a 0,72 | não |
| Capitais | Riscos + renda | +2,0 °C | +0,59 | −0,10 a 1,72 | não |
| Capitais | Riscos + renda | +3,0 °C | +1,52 | 0,06 a 3,68 | sim |
| Cidades | Só riscos | +1,5 °C | +0,26 | 0,09 a 0,59 | sim |
| Cidades | Só riscos | +2,0 °C | +0,45 | 0,06 a 1,07 | sim |
| Cidades | Só riscos | +3,0 °C | +0,82 | 0,03 a 2,02 | sim |
| Cidades | Riscos + renda | +1,5 °C | +0,27 | 0,15 a 0,57 | sim |
| Cidades | Riscos + renda | +2,0 °C | +0,64 | 0,41 a 1,16 | sim |
| Cidades | Riscos + renda | +3,0 °C | +1,56 | 1,02 a 2,57 | sim |

_Tabela 13 – Variação média prevista da expectativa de vida para o conjunto das unidades, em relação ao histórico previsto (`saida_so_riscos/delta_por_regiao.csv`). "Confiável" indica que o intervalo de 90% não inclui o zero._

| Recorte | Região | Cenário | Δ médio (anos) | IC 90% |
|---|---|---|---|---|
| País | Sub-Saharan Africa | +1,5 °C | +1,62 | 0,80 a 2,53 |
| País | Sub-Saharan Africa | +2,0 °C | +2,83 | 1,03 a 4,61 |
| País | Sub-Saharan Africa | +3,0 °C | +3,49 | 0,98 a 5,74 |
| País | Middle East & North Africa | +1,5 °C | −0,81 | −1,52 a −0,07 |
| País | Middle East & North Africa | +2,0 °C | −1,09 | −2,51 a −0,49 |
| País | Middle East & North Africa | +3,0 °C | −1,21 | −2,85 a −0,31 |
| País | Europe & Central Asia | +3,0 °C | −1,11 | −3,82 a −0,10 |
| Cidades | Sub-Saharan Africa | +1,5 °C | +1,75 | 0,89 a 2,05 |
| Cidades | Sub-Saharan Africa | +2,0 °C | +3,49 | 1,97 a 4,16 |
| Cidades | Sub-Saharan Africa | +3,0 °C | +4,74 | 2,43 a 6,09 |
| Cidades | South Asia | +2,0 °C | +0,46 | 0,04 a 1,17 |
| Cidades | South Asia | +3,0 °C | +1,80 | 0,57 a 3,83 |

_Tabela 14 – Variações regionais em que o intervalo de 90% não inclui o zero (versão só com riscos)._

![Δ por região](saida_so_riscos/G3_delta_regioes_so_riscos.png)
_Figura 22 – Variação prevista da expectativa de vida por região e cenário, na versão só com riscos, nos três recortes._

**Leitura.**

- **No recorte por país e por capitais, a versão só com riscos não prevê variação confiável** para o conjunto: os intervalos incluem o zero em todos os cenários.
- **No recorte por cidades, a variação é pequena e positiva** (+0,26 a +0,82 ano). Esse recorte, porém, é o de pior desempenho (R² = 0,07), e o resultado é puxado pelas cidades da África Subsaariana e do Sul da Ásia, que somam grande parte da base.
- **A África Subsaariana aparece "ganhando" de 1,6 a 4,7 anos** em todos os recortes com resultado confiável. A hipótese inicial era que o ganho vinha da queda dos dias favoráveis à malária em regiões muito quentes. O teste M4 mostrou que a malária explica só uma parte pequena desse ganho, e o modelo final mostrou que ele vinha principalmente de três variáveis com sinal invertido (ver *Testes de diagnóstico e modelo final*).
- **Oriente Médio e Norte da África e Europa e Ásia Central** são as únicas regiões com perda confiável no recorte por país (de −0,8 a −1,2 ano), associada ao aumento do calor extremo.
- **Na versão com renda**, o Ridge projeta ganhos de cerca de 1,5 a 1,8 ano a +3,0 °C. O aumento das ondas de calor, que têm coeficiente positivo por estarem associadas a países ricos, domina a projeção. Essa variação também não deve ser lida como efeito do clima.

#### Teste M4: o efeito da malária nas projeções

Na África Subsaariana, a mediana de dias favoráveis à malária cai de 211 no histórico para 191 a +3,0 °C, e o valor diminui em 61% das cidades da região. Já os dias favoráveis às arboviroses aumentam, em média, 28 dias (`saida_teste_m4/M4_T1_diagnostico_vetores.csv`).

| Recorte | A – Original | B – Sem vetores | C – Monotônico | D – Vetores congelados | E – Ondas de calor congeladas |
|---|---|---|---|---|---|
| País | +3,49 | +5,49 | −1,68 | +3,23 | +2,27 |
| Capitais | +2,82 (n.s.) | +5,94 | −1,73 | +2,46 (n.s.) | +2,09 (n.s.) |
| Cidades | +4,74 | +5,64 | +0,04 | +2,95 | +3,87 |

_Tabela 15 – Variação prevista da expectativa de vida na África Subsaariana a +3,0 °C, em anos, nas cinco versões do teste M4. "n.s." indica que o intervalo de 90% inclui o zero (`saida_teste_m4/M4_T4_regiao_foco_cenario_max.csv`)._

| Recorte | Contribuição dos vetores (A − D) | Contribuição das ondas de calor (A − E) |
|---|---|---|
| País | +0,26 (n.s.) | +1,22 (n.s.) |
| Capitais | +0,36 (n.s.) | +0,73 (n.s.) |
| Cidades | +1,79 | +0,87 |

_Tabela 16 – Parte do ganho da África Subsaariana a +3,0 °C que vem apenas da mudança nos vetores e nas ondas de calor, em anos._

![Teste M4](saida_teste_m4/M4_F3_regiao_foco_versoes.png)
_Figura 23 – Variação prevista para a África Subsaariana nas cinco versões do teste M4, com intervalo de 90%._

**Leitura.**

- **A malária não explica o ganho.** Sem as variáveis de vetores (B), o ganho na África aumenta, de +3,49 para +5,49 anos no recorte por país. Congelar os vetores (D) reduz o ganho em só 0,26 ano (7%) no recorte por país; a contribuição só é relevante no recorte por cidades (+1,79 ano, 38%).
- **Os vetores se compensam.** Na África, a queda da malária vem acompanhada do aumento das arboviroses, e um efeito anula parte do outro.
- **As ondas de calor pesam mais que a malária**, com +1,22 ano no recorte por país (35% do ganho), mas também não explicam todo o ganho.
- **O ganho só desaparece com a restrição monotônica** (C): a África passa a perder cerca de 1,7 ano. Ou seja, o ganho depende de relações em que mais risco aparece associado a mais anos de vida.
- **A malária é útil para explicar as diferenças entre países, mas não para projetar.** Sem os vetores, o R² cai de 0,34 para 0,22 no recorte por país; com a restrição monotônica, para 0,20.
- Algumas estimativas do recorte por cidades ficaram fora do próprio intervalo de 90% (por exemplo, a contribuição dos vetores, +1,79, com intervalo de +0,15 a +1,55), por isso esses valores devem ser lidos com cautela.

#### Teste T1: o clima além da renda

| Recorte | R² só renda | R² renda + clima (melhor) | Ganho do clima | R² do resíduo (renda) | R² do resíduo (renda + região) |
|---|---|---|---|---|---|
| País | 0,683 | 0,711 | +0,028 | +0,048 | −0,081 |
| Capitais | 0,659 | 0,686 | +0,027 | +0,003 | −0,108 |
| Cidades | 0,500 | 0,530 | +0,030 | −0,232 | −0,224 |

_Tabela 17 – Quanto o clima explica além da faixa de renda e além da renda e da região (validação cruzada; `saida_teste_t1/T1_T3_clima_alem_da_renda.csv`). O R² do resíduo mede quanto o clima explica da parte que a renda não explica._

| Risco | ρ todos os países | ρ dentro da mesma faixa de renda | ρ dentro da mesma renda e região |
|---|---|---|---|
| heatwave_count | +0,27 | +0,18 | −0,08 |
| heatwave_duration | +0,25 | +0,25 | −0,01 |
| Tmax95pctl_days | +0,26 | +0,15 | −0,07 |
| malaria_days | −0,38 | −0,24 | −0,04 |
| arbovirus_days | −0,33 | −0,15 | −0,03 |
| indice_calor | −0,33 | −0,12 | −0,15 |
| pr90pctl_days | −0,11 | −0,14 | +0,05 |

_Tabela 18 – Correlação de Spearman de cada risco com a expectativa de vida, no recorte por país (`saida_teste_t1/T1_T1_sinais_bruto_vs_dentro_da_renda.csv`)._

![Teste T1](saida_teste_t1/T1_F1_sinais_dentro_da_renda.png)
_Figura 24 – Correlação de cada risco com a expectativa de vida antes e depois de controlar a renda e dentro de cada faixa de renda._

**Leitura.**

- **O clima acrescenta pouco à renda, mas não por acaso.** Somar o clima à renda eleva o R² em 0,02 a 0,03. No teste de permutação, o clima real explicou 2,7% do resíduo, contra −13% em média com o clima embaralhado entre os países; nenhuma das 30 repetições superou o clima real (p = 0,032).
- **Quando a região entra na conta, o clima não acrescenta mais nada.** Controlando renda e região, o R² do resíduo é negativo em todos os recortes e modelos.
- **Entre países da mesma faixa de renda, o clima sozinho não prevê a expectativa de vida.** O R² fica negativo nas quatro faixas (de −0,20 a −0,74 no Random Forest).
- **Os sinais invertidos vêm da região, não só da renda.** As ondas de calor e os dias acima do percentil 95 continuam com sinal invertido entre países da mesma faixa de renda e só perdem esse sinal quando a comparação é feita dentro da mesma renda e região.
- **A malária só pesa onde há pobreza.** Dentro de cada faixa de renda, a correlação da malária com a expectativa de vida é de −0,48 na renda baixa e −0,34 na média-baixa, contra −0,04 e −0,14 nas faixas mais ricas.
- **O sinal da projeção depende do modelo.** Usando só o efeito do clima que não se confunde com a renda, o Ridge prevê +1,53 ano a +3,0 °C no recorte por país, e o modelo monotônico, −1,08.

#### Teste T2: validação por região

| Recorte | Versão | Modelo | R² validação aleatória | R² com a região fora do treino |
|---|---|---|---|---|
| País | Só renda | Ridge | 0,683 | 0,361 |
| País | Só região | Ridge | 0,694 | — |
| País | Só riscos | Ridge | −0,054 | −0,822 |
| País | Só riscos | Random Forest | 0,338 | −0,521 |
| País | Riscos + renda | Ridge | 0,696 | 0,349 |
| País | Riscos + renda | Random Forest | 0,711 | 0,242 |
| Capitais | Só riscos | Random Forest | 0,253 | −0,673 |
| Cidades | Só riscos | Random Forest | 0,074 | −0,220 |

_Tabela 19 – Validação aleatória × validação com cada região fora do treino (`saida_teste_t2/T2_T1_validacao_aleatoria_vs_regiao.csv`)._

| Região | Acerto só pelo clima (país) |
|---|---|
| Oriente Médio e Norte da África | 89% |
| África Subsaariana | 87% |
| Europa e Ásia Central | 81% |
| Leste Asiático e Pacífico | 27% |
| América Latina e Caribe | 27% |
| Sul da Ásia | 0% |
| América do Norte | 0% |
| **Total** | **64%** (2,3 vezes o acaso) |

_Tabela 20 – Acerto de um classificador que tenta identificar a região de cada país usando apenas os riscos climáticos (`saida_teste_t2/T2_T3_classificador_regiao.csv`)._

![Teste T2](saida_teste_t2/T2_F3_previsto_vs_real_por_regiao.png)
_Figura 25 – Expectativa de vida prevista para cada país quando a sua região não foi vista no treino: só riscos (esquerda) e riscos + renda (direita)._

**Leitura.**

- **Numa região que nunca viu, o clima sozinho erra mais do que a média.** O R² do Random Forest só com riscos cai de 0,34 para −0,52 no recorte por país e de 0,25 para −0,67 nas capitais.
- **O clima não ajuda a renda numa região nova.** Com cada região fora do treino, a renda sozinha tem R² de 0,36, e renda + clima, de 0,24 a 0,35.
- **A região sozinha explica tanto quanto renda e clima juntos** (R² de 0,69).
- **O clima funciona como uma "assinatura" da região.** Só pelos riscos climáticos, um classificador acerta a região em 64% dos países. As regiões tropicais (Leste Asiático, América Latina) são confundidas com a África, mas têm expectativa de vida muito maior: clima parecido não leva a expectativa de vida parecida.
- **O ponto central é a África Subsaariana.** Treinado sem ela, o modelo só com riscos prevê cerca de 71 a 72 anos para todos os países africanos, quando os valores reais vão de 48 a 62. O erro médio da região é de +16 a +17 anos só com riscos e de +11 a +13 anos com a renda. Em 1995–2014, a África Subsaariana tinha uma expectativa de vida muito menor do que clima e renda explicam, provavelmente por causas que não estão nas bases, como a epidemia de HIV/aids, conflitos e sistemas de saúde frágeis.
- **Dentro de cada região, o clima não ordena os países.** A correlação entre previsto e real dentro das regiões fica perto de zero só com riscos e sobe para 0,67 a 0,79 com a renda.

#### Teste T7: vulnerabilidade (clima × renda)

| Modelo | R² | Erro médio (anos) |
|---|---|---|
| Só renda | 0,683 | 4,04 |
| Renda + clima | 0,702 | 3,92 |
| Renda + clima + interação | 0,714 | 3,89 |
| Interação com sinais restritos | 0,715 | 3,83 |

_Tabela 21 – Validação cruzada (5 × 10) dos modelos do teste T7. A interação teve erro menor que o modelo sem interação em 58% das rodadas (`saida_teste_t7/T7_T2_validacao_modelos.csv`)._

| Risco (+1 desvio-padrão) | Renda baixa | Média-baixa | Média-alta | Renda alta |
|---|---|---|---|---|
| malaria_days (≈ 114 dias/ano) | −3,44\* | −2,89\* | −2,30\* | −1,72\* |
| pr90pctl_days (≈ 16 dias/ano) | −1,97\* | −1,18\* | −0,36 | +0,52 |
| indice_calor (≈ 0,8) | −1,22 | −1,06\* | −0,84\* | −0,60\* |
| arbovirus_days (≈ 78 dias/ano) | +0,89 | +1,20 | +1,56\* | +1,83\* |

_Tabela 22 – Efeito de um aumento de 1 desvio-padrão em cada risco sobre a expectativa de vida, em anos, por faixa de renda (modelo com interação, sem restrição). \* = intervalo de 90% não inclui o zero (`saida_teste_t7/T7_T3_efeito_por_faixa.csv`)._

| País | Região | Faixa de renda | Δ a +3,0 °C (anos) |
|---|---|---|---|
| Malawi | África Subsaariana | Baixa | −2,86 |
| Iêmen | Oriente Médio e Norte da África | Baixa | −2,62 |
| Mauritânia | África Subsaariana | Média-baixa | −2,15 |
| Sudão | África Subsaariana | Baixa | −1,81 |
| Zâmbia | África Subsaariana | Média-baixa | −1,38 |
| Paquistão | Sul da Ásia | Média-baixa | −1,35 |

_Tabela 23 – Países com maior perda prevista a +3,0 °C no modelo com interação e sinais restritos (`saida_teste_t7/T7_T6_paises_mais_afetados.csv`)._

![Teste T7](saida_teste_t7/T7_F2_efeito_por_faixa.png)
_Figura 26 – Efeito de cada risco sobre a expectativa de vida, por faixa de renda, no modelo livre e no modelo com sinais restritos._

![Mapa de vulnerabilidade](saida_teste_t7/T7_F5_mapa_vulnerabilidade.png)
_Figura 27 – Variação prevista por cidade a +3,0 °C (modelo com interação e sinais restritos)._

**Leitura.**

- **A malária custa o dobro de anos nos países pobres:** −3,44 anos na renda baixa contra −1,72 na alta, para o mesmo aumento de dias favoráveis. A chuva intensa segue o mesmo padrão e só tem efeito claro nas faixas mais pobres.
- **As arboviroses aparecem com o sinal trocado** no modelo livre, provavelmente porque dividem com a malária quase a mesma informação. Com a restrição de sinal, o efeito delas vai a zero.
- **A interação melhora pouco as previsões** (58% das rodadas). Ela deve ser apresentada como um padrão consistente, não como efeito comprovado.
- **O ganho da África desaparece.** Com sinais restritos, a variação prevista para a África Subsaariana a +3,0 °C é de −0,19 ano (não confiável). Na renda baixa, a queda da malária ainda empurra a previsão para cima (+0,29 ano), mas o calor (−0,28) e a chuva intensa (−0,39) pesam mais, e o resultado é −0,38 ano.
- **As variações continuam pequenas:** de −0,36 ano na renda baixa a +0,04 na média-baixa; no total, −0,12 ano (não confiável).
- **Os mais afetados são países pobres com cidades de planalto ou clima seco.** Entre as cidades, Hargeisa (Somália, −4,64 anos), Taiz (Iêmen, −4,31) e Karachi (Paquistão, −3,08). Em cidades de altitude, os dias favoráveis à malária aumentam com o aquecimento (Lubumbashi, +103 dias; Yaoundé, +94), ao contrário das cidades tropicais de baixa altitude.

#### Modelo final consolidado

| Modelo | Variáveis climáticas | V1 – Só riscos: R² | V2 – Riscos + renda: R² | V2: erro médio (anos) | V2: Δ a +3,0 °C (anos) |
|---|---|---|---|---|---|
| Ridge livre (referência) | 9 | −0,054 | 0,696 | 3,96 | +2,13 |
| Random Forest livre (referência) | 9 | 0,333 | 0,710 | 3,82 | +1,15 |
| Ridge livre | 6 | 0,041 | 0,692 | 3,92 | −0,38 |
| **Ridge com sinais** | 6 | 0,049 | **0,696** | **3,84** | **−0,41** |
| Random Forest monotônico | 6 | 0,231 | 0,708 | 3,80 | −0,39 |
| Gradient Boosting monotônico | 6 | 0,221 | 0,694 | 3,94 | −0,55 |

_Tabela 24 – Validação cruzada e variação prevista para o conjunto dos países a +3,0 °C, recorte por país (`saida_modelo_final/FIN_T1_validacao.csv` e `saida_modelo_final/FIN_T3_concordancia_de_sinal.csv`)._

| Região | +1,5 °C | +2,0 °C | +3,0 °C | IC 90% (+3,0 °C) | Faixa entre os modelos restritos (+3,0 °C) |
|---|---|---|---|---|---|
| Oriente Médio e Norte da África | −0,29 | −0,36 | −0,77 | −1,16 a −0,25 | −1,06 a −0,31 |
| América do Norte | −0,04 | −0,22 | −0,47 | −0,67 a −0,27 | −1,16 a −0,47 |
| África Subsaariana | −0,10 | −0,19 | −0,42 | −0,66 a −0,21 | −0,42 a −0,23 |
| Europa e Ásia Central | −0,12 | −0,22 | −0,38 | −0,52 a −0,23 | −1,21 a −0,38 |
| Leste Asiático e Pacífico | −0,21 | −0,28 | −0,28 | −0,45 a −0,08 | −0,61 a −0,28 |
| América Latina e Caribe | −0,01 | −0,25 | −0,27 | −0,41 a −0,15 | −0,27 a +0,07 |
| Sul da Ásia | −0,05 | −0,02 | −0,22 | −0,37 a −0,09 | −0,22 a +0,20 |
| **Todas** | **−0,12** | **−0,23** | **−0,41** | **−0,62 a −0,21** | **−0,55 a −0,39** |

_Tabela 25 – Variação prevista da expectativa de vida pelo modelo final (Ridge com sinais, país, riscos + renda), em anos (`saida_modelo_final/FIN_T4_projecao_modelo_final.csv`)._

![Concordância entre modelos](saida_modelo_final/FIN_F2_concordancia_V2.png)
_Figura 28 – Variação prevista a +3,0 °C por região e modelo, versão com renda. À esquerda da linha, os modelos de referência com as 9 variáveis. \* = intervalo de 90% não inclui o zero._

![Modelo final](saida_modelo_final/FIN_F3_modelo_final.png)
_Figura 29 – Projeção do modelo final por região a +3,0 °C e para o conjunto dos países em cada cenário, comparada com a referência._

![Importância no modelo final](saida_modelo_final/FIN_F4_importancia_modelo_final.png)
_Figura 30 – Importância das variáveis e coeficientes do modelo final._

**Leitura.**

- **O "ganho" vinha das três variáveis com sinal invertido.** O Ridge com as 9 variáveis previa +2,13 anos a +3,0 °C. O mesmo Ridge, **sem nenhuma restrição**, apenas sem heatwave_count, heatwave_duration e Tmax95pctl_days, prevê −0,38. A perda, portanto, não é imposta pela regra de sinal.
- **A coerência não custou precisão.** Na versão com renda, todos os modelos ficam entre 0,69 e 0,71 de R². As três variáveis removidas não ajudavam a explicar a expectativa de vida; só distorciam as projeções.
- **Os modelos concordam em todos os recortes.** Nas seis combinações de recorte e versão, os três modelos restritos preveem perda para o conjunto, com intervalo confiável nos três; os modelos de referência previam ganho de +1,3 a +4,3 anos.
- **A perda cresce com o aquecimento:** −0,12 ano a +1,5 °C, −0,23 a +2,0 °C e −0,41 a +3,0 °C. É a primeira vez no projeto que a projeção piora de forma consistente a cada nível de aquecimento.
- **Nenhuma região ganha.** A maior perda é no Oriente Médio e Norte da África (−0,77 ano). A África Subsaariana passa a perder 0,42 ano. No Sul da Ásia e na América Latina, outros modelos restritos preveem pequeno ganho, por isso o resultado dessas duas regiões não é robusto.
- **A renda continua explicando quase tudo.** No modelo final, a importância das faixas de renda soma cerca de 5,4 anos de erro, contra cerca de 0,25 dos riscos climáticos (chuva intensa, malária e índice de calor). A restrição zerou os efeitos de seca, arboviroses e maior chuva diária.
- **A perda é pequena.** 0,41 ano equivale a cerca de 5 meses, contra um erro médio de 3,84 anos. Os valores indicam direção e ordem de grandeza, não uma previsão exata. O intervalo de 90% mede só a variação estatística do modelo escolhido, não a incerteza da escolha do modelo.

### Análise comparativa dos modelos

O **Random Forest** foi o melhor modelo na versão só com riscos nos três recortes. Ele capta relações não lineares, como a da malária, que é bimodal entre as cidades, mas extrapola mal: para valores de clima fora da faixa vista no treino, a previsão fica presa ao valor da última folha. O **Ridge** não consegue explicar a expectativa de vida só com o clima (R² negativo nos três recortes), mas foi o escolhido em todas as versões com renda, porque é mais simples e tem erro equivalente ao das árvores. O **Gradient Boosting com restrição monotônica** teve desempenho intermediário: a restrição deixa as projeções mais coerentes com a direção esperada, mas reduz o R².

A comparação entre todas as variações leva à mesma conclusão por caminhos diferentes. Com variáveis socioeconômicas, o R² chega a 0,80 (modelo-teste, v2 e v2 com PIB); com a faixa de renda, a 0,71; só com clima, fica em 0,34 no melhor caso. Em todas as versões, a riqueza explica muito mais a expectativa de vida do que a exposição climática.

Os testes da Sprint 3 explicam por que os resultados mudavam tanto entre modelos. O Random Forest e o Ridge livres usavam três variáveis com sinal invertido, que refletem o tipo de clima de cada região, e por isso projetavam ganho de expectativa de vida com o aquecimento. Sem essas variáveis, Ridge, Random Forest e Gradient Boosting, com ou sem restrição, passam a concordar em uma perda pequena, com praticamente o mesmo desempenho (R² entre 0,69 e 0,71 na versão com renda). O modelo escolhido foi o **Ridge com sinais restritos**, por ter erro equivalente ao das árvores, ser fácil de interpretar e projetar de forma suave fora da faixa de clima vista no treino.

Os modelos compartilham três limitações:

1. **Associação, não causa.** Eles comparam países diferentes no mesmo período. A relação aprendida entre países (por exemplo, "mais malária, menos anos de vida") não equivale ao que acontece com um mesmo país quando ele esquenta.
2. **Alvo nacional.** Nos recortes por capitais e por cidades, a expectativa de vida continua sendo a média do país, porque as bases do projeto não trazem a expectativa de vida por cidade.
3. **Cenários não são datas.** Os cenários representam níveis de aquecimento global, não anos no calendário, e a faixa de renda usada é a classificação atual do Banco Mundial, não a de 1995–2014.
4. **Clima e região se confundem.** Como mostrou o teste T2, os riscos climáticos funcionam como uma assinatura das regiões, e a relação aprendida entre clima e expectativa de vida reflete, em grande parte, a diferença da África Subsaariana em relação ao resto do mundo, que tem causas fora das bases do projeto.

#### Distribuição do modelo

Os notebooks exportam as previsões e as métricas de validação nos arquivos `saida_so_riscos/previsoes_para_excel.xlsx` e `saida_so_riscos/validacao_para_excel.xlsx`, no formato da planilha `Base_Definitiva_Clima_ExpectativaVida.xlsx`, que reúne as bases tratadas, painéis por país, risco e cidade e uma área para comparar as previsões dos diferentes modelos. O modelo final treinado está salvo em `saida_modelo_final/modelo_final.joblib`, e as previsões de todos os testes (M4, T1, T7 e modelo final) seguem o mesmo formato.

### Conclusão

Na Sprint 2, a equipe fez a análise exploratória das bases do projeto e encontrou problemas de qualidade que afetavam o primeiro modelo. Na Sprint 3, esses problemas foram tratados no pré-processamento, usando apenas as duas bases do projeto. Os códigos −9999 viraram valores ausentes, dois riscos inconsistentes foram removidos, a expectativa de vida foi recuperada (vírgula decimal, colunas deslocadas e picos implausíveis), quatro indicadores de temperatura redundantes foram reunidos em um índice de calor, e as variáveis assimétricas receberam transformação logarítmica e padronização. O resultado é uma base com 991 cidades e 139 países, 9 variáveis climáticas e a expectativa de vida média de 1995–2014.

Com essa base, o modelo que usa apenas os riscos climáticos mostrou que o clima, sozinho, explica uma parte pequena das diferenças de expectativa de vida entre países (no máximo 34%), e de forma não linear. Incluir a faixa de renda praticamente dobra o poder de explicação, o que confirma que boa parte da relação entre clima e longevidade reflete diferenças de riqueza.

Os testes seguintes aprofundaram essa conclusão. O pouco que o clima explica além da renda é detectável, mas não se separa da região: numa região que o modelo não viu no treino, o clima sozinho erra mais do que a média, e os riscos climáticos permitem identificar a região de um país em 64% dos casos. A relação aprendida entre clima e expectativa de vida reflete, em grande parte, a menor expectativa de vida da África Subsaariana, que nem o clima nem a renda explicam.

O ganho de expectativa de vida que os primeiros modelos previam para a África Subsaariana não vinha principalmente da malária, como se supunha, e sim de três variáveis com sinal invertido, que refletem o tipo de clima de cada região e não o perigo do calor. Sem elas, todos os modelos concordam em uma perda pequena e crescente com o aquecimento: cerca de 0,1 ano a +1,5 °C, 0,2 a +2,0 °C e 0,4 a +3,0 °C, em todas as regiões, mais acentuada no Oriente Médio e Norte da África. O efeito mais consistente encontrado é o de vulnerabilidade: o mesmo risco climático pesa mais nos países de renda baixa, e as maiores perdas projetadas se concentram em países pobres com cidades de planalto ou clima seco, como Malawi, Iêmen, Mauritânia e Sudão.

Os próximos passos são repetir as projeções com mais reamostragens (100), incorporar a interação entre clima e renda ao modelo final e, sobretudo, mudar a forma dos dados. Com as bases atuais, o modelo compara países diferentes num mesmo período e não consegue separar o clima da região. Dados ao longo do tempo (o mesmo país em anos mais quentes e mais frios), indicadores mais sensíveis ao clima, como mortalidade por calor ou por malária, e uma expectativa de vida subnacional permitiriam aproximar a análise de um efeito causal.

### Linha do tempo das variações

| # | Etapa | Notebook / pasta | Base usada | O que foi feito | Principal resultado | O que motivou a etapa seguinte |
|---|---|---|---|---|---|---|
| 1 | **Sprint 1** – definição do escopo | — | Riscos climáticos, expectativa de vida, carbono e bases brasileiras | Tema, problema, objetivos, público-alvo e seleção das bases | Escopo inicial com seis bases | As bases de carbono e brasileiras tinham granularidade incompatível com o país e foram retiradas |
| 2 | **Sprint 2** – análise exploratória | `EDA_Sprint2_Clima_ExpectativaVida.ipynb` | Riscos climáticos, City info, expectativa de vida | Estatísticas descritivas, figuras F01–F14 e tabelas T01–T18 | Calor cresce com o aquecimento; malária diminui em regiões quentes; renda separa mais os países do que o clima | Encontrados −9999 em drought_days, Twb31_days corrompido, landsliderisk_days inconsistente e vírgula decimal perdida na expectativa de vida |
| 3 | **Modelo-teste (v1)** | `Projeto_Clima_v1` – `Modelo_Preditivo_Clima_ExpectativaVida.ipynb` + KNIME | Base bruta + 4 indicadores do Banco Mundial (API) | Ridge, Random Forest e Gradient Boosting, com e sem variáveis socioeconômicas; aplicação no KNIME | Random Forest com R² 0,80 e MAE 2,95; só clima, R² 0,35; África Subsaariana com "ganho" de até +1,5 ano | Análise crítica: Δ menores que o erro, Excel do KNIME com só uma coluna e suspeita de cobertura diferente entre cenários |
| 4 | **v2** | `Projeto_Clima_v2` | Base bruta + 3 indicadores (PIB falhou no download) | Painel balanceado, Ridge em caso de empate, importância fora da amostra, bootstrap | Ridge com R² 0,796 e MAE 3,16; cobertura idêntica entre cenários; Twb31_days com salto de 245 dias | Faltou o PIB e o modelo dependia da internet |
| 5 | **Capitais** | `Projeto_Clima_Capitais` | Base bruta, clima só da capital + renda | Testar se a capital representa melhor o país | R² 0,71; só clima, 0,25; nenhum cenário com variação confiável | Sem a base subnacional, o alvo continuava nacional; a hipótese não pôde ser testada de fato |
| 6 | **v2 com PIB** e correção do KNIME | `Projeto_Clima_v2_com_PIB` | Base bruta + 4 indicadores salvos localmente | Mesmo código da v2 com o PIB; Excel Writer ligado à saída certa do Pivot | Ridge com R² 0,800 e MAE 3,09; KNIME exportando 139 países × 4 cenários | Resultados ainda afetados pelos erros de dados; decisão de corrigir a base antes de novos modelos |
| 7 | **Sprint 3** – pré-processamento | `01_Sprint3_PreProcessamento.ipynb` | Apenas as duas bases do projeto | −9999 → vazio, remoção de 2 riscos, correção da expectativa de vida, índice de calor, log, padronização, codificação | Base tratada com 991 cidades, 139 países e 9 variáveis climáticas | Medir o efeito do clima sem depender de fontes externas |
| 8 | **Modelo só com riscos** | `02_Modelo_So_Riscos_Climaticos.ipynb` | Base tratada da Sprint 3 | 3 recortes (país, capitais, cidades) × 2 versões (só riscos e riscos + renda) × 4 algoritmos, com bootstrap | Só riscos: R² de 0,34 (país), 0,25 (capitais) e 0,07 (cidades); com renda, de 0,55 a 0,71 | Separar melhor clima e renda e buscar um alvo subnacional para as cidades |
| 9 | **Teste M4** – efeito da malária | `03_Teste_M4_Malaria.ipynb` | Base tratada | 5 versões: original, sem vetores, monotônica, vetores congelados e ondas de calor congeladas | A malária explica só 7% do ganho da África no recorte por país; o ganho só some com a restrição monotônica | Verificar se o efeito do clima é, na verdade, efeito da renda |
| 10 | **Teste T1** – clima além da renda | `04_Teste_T1_Clima_Alem_da_Renda.ipynb` | Base tratada | Clima aplicado ao resíduo da renda; teste de permutação; correlações dentro das faixas de renda | O clima acrescenta 0,02 a 0,03 ao R² (p = 0,032), mas nada quando a região entra; sinais invertidos vêm da região | Medir diretamente a confusão entre clima e região |
| 11 | **Teste T2** – validação por região | `05_Teste_T2_Validacao_por_Regiao.ipynb` | Base tratada | Cada região fora do treino; classificador de região pelo clima | Só riscos: R² de −0,52 numa região nova; clima identifica a região em 64% dos casos; África superestimada em 11 a 17 anos | Mudar a pergunta para onde o clima pesa mais |
| 12 | **Teste T7** – vulnerabilidade | `06_Teste_T7_Vulnerabilidade_Clima_Renda.ipynb` | Base tratada | Interação clima × renda, com e sem restrição de sinal | Malária: −3,4 anos na renda baixa × −1,7 na alta; ganho da África desaparece | Consolidar um modelo coerente para as projeções |
| 13 | **Modelo final consolidado** | `07_Modelo_Final_Consolidado.ipynb` | Base tratada, sem 3 variáveis com sinal invertido | 4 algoritmos (3 com restrição de sinal) + 2 de referência, 3 recortes, 2 versões | Ridge com sinais: R² 0,70; perda de 0,41 ano a +3,0 °C, todos os modelos concordam | Próxima etapa: dados ao longo do tempo e alvo subnacional |

_Tabela 26 – Linha do tempo das variações do projeto até a Sprint 3._

```mermaid
flowchart LR
    S1["Sprint 1<br/>Escopo e bases"] --> S2["Sprint 2<br/>Análise exploratória"]
    S2 --> V1["Modelo-teste v1<br/>R² 0,80 · só clima 0,35"]
    V1 --> V2["v2<br/>painel balanceado, Ridge, bootstrap<br/>R² 0,796 (sem PIB)"]
    V2 --> CAP["Capitais<br/>R² 0,71 · só clima 0,25"]
    V2 --> V2P["v2 com PIB + KNIME corrigido<br/>R² 0,800"]
    CAP --> S3["Sprint 3<br/>Pré-processamento"]
    V2P --> S3
    S3 --> SR["Modelo só com riscos<br/>país 0,34 · capitais 0,25 · cidades 0,07"]
    SR --> M4["Teste M4<br/>malária explica pouco do ganho"]
    M4 --> T1["Teste T1<br/>clima além da renda: +0,03"]
    T1 --> T2["Teste T2<br/>clima não generaliza entre regiões"]
    T2 --> T7["Teste T7<br/>malária pesa 2× mais na renda baixa"]
    T7 --> FIN["Modelo final<br/>R² 0,70 · −0,41 ano a +3,0 °C"]
```

_Figura 31 – Sequência das variações do modelo. Nas primeiras etapas, os valores são o R² da validação cruzada._

## REFERÊNCIAS

**[1]** – _FRIEDLINGSTEIN, Pierre et al. **Global Carbon Budget 2024**. Earth System Science Data, v. 17, p. 965–1039, 2025._

**[2]** – _IPCC. **Climate Change 2022: Impacts, Adaptation and Vulnerability**. Contribution of Working Group II to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change. Cambridge: Cambridge University Press, 2022._

**[3]** – _WONG, T.; MACKRES, E. **City-scale, city-relevant climate-hazard indicators under 1.5°C, 2.0°C, and 3.0°C of global warming**. Technical Note. Washington, DC: World Resources Institute, 2024. Disponível em: <https://doi.org/10.46830/writn.23.00154>._

**[4]** – _WONG, T.; SWITZER, P. **Estimating future local climate hazard probabilities**. Technical Note. Washington, DC: World Resources Institute, 2023. Disponível em: <https://doi.org/10.46830/writn.22.00074>._

**[5]** – _WORLD HEALTH ORGANIZATION. **Climate change and health**. Fact sheet. Genebra: WHO, 2023._

**[6]** – _WORLD BANK. **World Development Indicators**: Life expectancy at birth, total (years) – SP.DYN.LE00.IN; NY.GDP.PCAP.PP.KD; SH.XPD.CHEX.GD.ZS; SH.H2O.BASW.ZS; SP.URB.TOTL.IN.ZS. Washington, DC: World Bank. Disponível em: <https://data.worldbank.org>._

**[7]** – _WORLD BANK. **World Bank Country and Lending Groups**. Washington, DC: World Bank. Disponível em: <https://datahelpdesk.worldbank.org/knowledgebase/articles/906519>._

**[8]** – _FLORCZYK, A. et al. **GHS Urban Centre Database 2015**, multitemporal and multidimensional attributes, R2019A. European Commission, Joint Research Centre (JRC), 2019._

**[9]** – _PEDREGOSA, F. et al. **Scikit-learn: Machine Learning in Python**. Journal of Machine Learning Research, v. 12, p. 2825–2830, 2011._

## APÊNDICES

**Código (armazenado no repositório)**

- `EDA_Sprint2_Clima_ExpectativaVida.ipynb` – análise exploratória (Sprint 2)
- `Modelo_Preditivo_Clima_ExpectativaVida.ipynb` – modelo-teste (Sprint 2)
- `01_Sprint3_PreProcessamento.ipynb` e `01_Sprint3_PreProcessamento.html` – pré-processamento (Sprint 3)
- `02_Modelo_So_Riscos_Climaticos.ipynb` e `02_Modelo_So_Riscos_Climaticos.html` – modelo apenas com riscos climáticos (Sprint 3)
- `Projeto_Clima_v1/`, `Projeto_Clima_v2/`, `Projeto_Clima_Capitais/` e `Projeto_Clima_v2_com_PIB/` – testes intermediários entre a Sprint 2 e a Sprint 3
- `03_Teste_M4_Malaria.ipynb` e `03_Teste_M4_Malaria.html` – teste do efeito da malária nas projeções
- `04_Teste_T1_Clima_Alem_da_Renda.ipynb` e `04_Teste_T1_Clima_Alem_da_Renda.html` – teste do clima além da renda
- `05_Teste_T2_Validacao_por_Regiao.ipynb` e `05_Teste_T2_Validacao_por_Regiao.html` – validação por região
- `06_Teste_T7_Vulnerabilidade_Clima_Renda.ipynb` e `06_Teste_T7_Vulnerabilidade_Clima_Renda.html` – vulnerabilidade (clima × renda)
- `07_Modelo_Final_Consolidado.ipynb` e `07_Modelo_Final_Consolidado.html` – modelo final consolidado

**Artefatos (armazenados no repositório)**

- `figuras/` (F01–F14) e `tabelas/` (T01–T18) – análise exploratória
- `saida_sprint3/figuras/` (F15–F19), `saida_sprint3/tabelas/` (T19–T29) e `saida_sprint3/bases/` – pré-processamento e bases tratadas
- `saida_so_riscos/` – validação, importância, coeficientes, projeções e gráficos G1–G3
- `saida_teste_m4/`, `saida_teste_t1/`, `saida_teste_t2/` e `saida_teste_t7/` – tabelas, figuras e previsões dos testes de diagnóstico
- `saida_modelo_final/` – validação, concordância entre modelos, projeção, importância e modelo treinado (`modelo_final.joblib`)
- `Base_Definitiva_Clima_ExpectativaVida.xlsx` – base tratada com painéis
- Fluxo KNIME e `previsoes_knime.xlsx` – modelo-teste (versão corrigida na pasta `Projeto_Clima_v2_com_PIB/`)
- `dados_complementares/` – indicadores do Banco Mundial salvos localmente, usados na v2 com PIB

**Apresentação final** (armazenada no repositório)

**Vídeo de apresentação** (armazenado no repositório)
