# Expectativa de vida sob pressão climática

_Em busca de regiões que apresentam maior vulnerabilidade em cenários de aquecimento global_

Trabalho do curso de **Ciência de Dados** da PUC Minas que investiga se os países cujas cidades estão mais expostas a riscos climáticos (calor extremo, seca, chuva intensa e condições favoráveis a mosquitos) têm, ou terão, menor expectativa de vida, e onde esse efeito pesa mais.

> 🎯 **Apresentação:** [baixar a apresentação (PowerPoint)](https://github.com/GustavoDumont/Expectativa_de_vida_sob_pressao_climatica/raw/main/Expectativa_de_Vida_sob_Pressao_Climatica.pptx), com a história do estudo, os principais resultados e um apêndice técnico.

> 📄 **Documentação completa:** [`docs.md`](docs.md) traz o problema, os objetivos, o dicionário de dados, a análise exploratória, o pré-processamento, todos os modelos e testes, os resultados e as referências.

---

## Principais resultados

| | Resultado |
|---|---|
| **O clima, sozinho, explica pouco** | No máximo 34% das diferenças de expectativa de vida entre países (R² = 0,34). Com a faixa de renda, 71%. |
| **Clima e região se confundem** | Numa região que o modelo não viu no treino, o clima sozinho erra mais do que a média. Só pelos riscos climáticos, é possível identificar a região de 64% dos países. |
| **O "ganho" da África era um artefato** | Os primeiros modelos previam ganho de expectativa de vida na África Subsaariana com o aquecimento. O ganho vinha de três variáveis com sinal invertido, e não da queda da malária, como se supunha. |
| **Vulnerabilidade** | O mesmo aumento de dias favoráveis à malária está associado a −3,4 anos de expectativa de vida nos países de renda baixa e a −1,7 nos de renda alta. |
| **Projeção do modelo final** | Perda pequena e crescente com o aquecimento: −0,12 ano a +1,5 °C, −0,23 a +2,0 °C e **−0,41 a +3,0 °C**, em todas as regiões, maior no Oriente Médio e Norte da África. |

![Projeção do modelo final](saida_modelo_final/FIN_F3_modelo_final.png)

_Variação prevista da expectativa de vida pelo modelo final (Ridge com sinais restritos), por região a +3,0 °C e para o conjunto dos países em cada cenário, comparada com o modelo de referência que previa ganho._

![Mapa de vulnerabilidade](saida_teste_t7/T7_F5_mapa_vulnerabilidade.png)

_Variação prevista da expectativa de vida por cidade a +3,0 °C._

**Limitações.** Os modelos comparam países diferentes no mesmo período e mostram associação, não causa. Os cenários são níveis de aquecimento global, não datas, e a renda fica congelada nas projeções. As variações previstas são menores que o erro médio do modelo (3,8 anos) e indicam direção e ordem de grandeza.

---

## Dados

| Base | Fonte | Uso |
|---|---|---|
| Riscos climáticos de 996 cidades em 140 países, no período histórico (1995–2014) e nos cenários de +1,5, +2,0 e +3,0 °C | World Resources Institute (WRI), [doi:10.46830/writn.23.00154](https://doi.org/10.46830/writn.23.00154) | Variáveis explicativas |
| Expectativa de vida ao nascer, 1960–2024 (indicador SP.DYN.LE00.IN) | [Banco Mundial – World Development Indicators](https://data.worldbank.org/indicator/SP.DYN.LE00.IN) | Variável-alvo (média de 1995–2014) |
| Região, faixa de renda e população das cidades | Aba _City info_ da base do WRI | Apoio |
| PIB per capita, gasto com saúde, água potável e população urbana | Banco Mundial (pasta `dados_complementares/`) | Apenas nos testes intermediários |

As duas planilhas originais (cerca de 50 MB) não estão no repositório. Para reproduzir a análise, baixe-as nas fontes acima e salve-as em uma pasta `dados/` na raiz do projeto, com os nomes `Riscos_Climaticos_Mundial.xlsx` e `Expectativa_Vida_Mundial.xlsx`.

---

## Metodologia

```mermaid
flowchart LR
    A["Análise exploratória<br/>(Sprint 2)"] --> B["Pré-processamento<br/>(notebook 01)"]
    B --> C["Modelo só com riscos<br/>(notebook 02)"]
    C --> D["Teste M4<br/>malária"]
    D --> E["Teste T1<br/>clima além da renda"]
    E --> F["Teste T2<br/>validação por região"]
    F --> G["Teste T7<br/>vulnerabilidade"]
    G --> H["Modelo final<br/>(notebook 07)"]
```

- **Pré-processamento:** conversão do código −9999 em valor ausente, remoção de dois riscos inconsistentes entre o histórico e o futuro, recuperação da expectativa de vida (vírgula decimal perdida, colunas deslocadas e picos implausíveis), índice de calor, transformação logarítmica, padronização e codificação da renda.
- **Modelos:** Ridge, Random Forest e Gradient Boosting, em três recortes (país, capitais e cidades), com e sem a faixa de renda. No modelo final, três dos algoritmos são impedidos de aprender que mais risco climático aumenta a expectativa de vida.
- **Avaliação:** validação cruzada repetida (no recorte por cidades, os grupos são formados por país), validação com cada região fora do treino e intervalos de incerteza por bootstrap.

---

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| [`docs.md`](docs.md) | Documentação completa do trabalho |
| `EDA_Sprint2_Clima_ExpectativaVida.ipynb` | Análise exploratória (Sprint 2) |
| `Modelo_Preditivo_Clima_ExpectativaVida.ipynb` | Modelo-teste (Sprint 2) |
| `01_Sprint3_PreProcessamento.ipynb` | Pré-processamento e bases tratadas |
| `02_Modelo_So_Riscos_Climaticos.ipynb` | Modelo só com riscos climáticos |
| `03_Teste_M4_Malaria.ipynb` | Teste do efeito da malária nas projeções |
| `04_Teste_T1_Clima_Alem_da_Renda.ipynb` | Quanto o clima explica além da renda |
| `05_Teste_T2_Validacao_por_Regiao.ipynb` | Validação com cada região fora do treino |
| `06_Teste_T7_Vulnerabilidade_Clima_Renda.ipynb` | Efeito do clima por faixa de renda |
| `07_Modelo_Final_Consolidado.ipynb` | Modelo final e projeções |
| `*.html` | Versões dos notebooks que abrem no navegador, sem precisar do Jupyter |
| `figuras/`, `tabelas/` | Figuras e tabelas da análise exploratória |
| `saida_sprint3/` | Bases tratadas, tabelas e figuras do pré-processamento |
| `saida_so_riscos/`, `saida_teste_*/`, `saida_modelo_final/` | Resultados de cada modelo e teste |
| `Projeto_Clima_*/` | Testes intermediários entre a Sprint 2 e a Sprint 3, incluindo o fluxo KNIME |
| `Base_Definitiva_Clima_ExpectativaVida.xlsx` | Base tratada em Excel, com painéis por país, risco e cidade |

---

## Como reproduzir

1. Instale o [Anaconda](https://www.anaconda.com/download) (Python 3.11 ou superior).
2. Clone o repositório e instale as bibliotecas:
   ```bash
   git clone https://github.com/GustavoDumont/Expectativa_de_vida_sob_pressao_climatica.git
   cd Expectativa_de_vida_sob_pressao_climatica
   pip install -r requirements.txt
   ```
3. Coloque as duas planilhas originais na pasta `dados/` (ver [Dados](#dados)).
4. Abra o JupyterLab (`jupyter lab`) e rode os notebooks **em ordem, de 01 a 07** (*Run → Run All Cells*). O notebook 01 gera as bases tratadas usadas por todos os outros.

| Notebook | Tempo aproximado |
|---|---|
| 01 – Pré-processamento | 5 a 10 min (a 1ª leitura da base de clima é a parte mais lenta) |
| 02 – Só riscos | 10 a 15 min |
| 03 a 06 – Testes | 3 a 20 min cada |
| 07 – Modelo final | 15 a 25 min |

No Windows 11, se aparecer um erro relacionado a `wmic`, rode `setx LOKY_MAX_CPU_COUNT 4` no Anaconda Prompt e abra o Jupyter de novo.

---

## Equipe

- Ana Madsen da Matta M Safe
- Guilherme Borges
- Gustavo Freitas Gomes Dumont
- Isabella Cristina Timóteo dos Santos
- Thainara Santos Rosa

**Professor:** Gabriel Barbosa de Fonseca
Curso de Ciência de Dados, Unidade Praça da Liberdade – Instituto de Informática e Ciências Exatas, PUC Minas, Belo Horizonte – MG.
