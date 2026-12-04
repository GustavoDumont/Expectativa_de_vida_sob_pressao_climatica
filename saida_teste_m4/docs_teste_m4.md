
#### Teste M4: o efeito da malária nas projeções

Em todos os modelos anteriores, a Sub-Saharan Africa aparece ganhando anos de expectativa de vida com o aquecimento. Para verificar se esse ganho vem da redução dos dias favoráveis à malária e às arboviroses, o notebook `03_Teste_M4_Malaria.ipynb` comparou quatro versões do modelo só com riscos: **A – Original** (Random Forest com as 9 variáveis climáticas), **B – Sem vetores** (sem malaria_days e arbovirus_days), **C – Monotônico** (Gradient Boosting impedido de aprender que mais risco aumenta a expectativa de vida) **D – Vetores congelados** (mesmo modelo da A, mas com a malária e as arboviroses mantidas no valor do histórico nos cenários futuros) e **E – Ondas de calor congeladas** (o mesmo, com o número e a duração das ondas de calor). As diferenças A − D e A − E medem quanto da variação vem apenas da mudança nos vetores e nas ondas de calor.

**Diagnóstico.** Na Sub-Saharan Africa, a mediana de dias favoráveis à malária passa de 211 no histórico para 191 no cenário 3.0C, e o valor diminui em 61% das cidades da região (no conjunto, em 57%).

| Recorte | Versão | R² | MAE (anos) |
|---|---|---|---|
| País | A – Original | 0,338 | 6,31 |
| País | B – Sem vetores | 0,223 | 6,79 |
| País | C – Monotônico | 0,200 | 6,68 |
| Capitais | A – Original | 0,253 | 6,55 |
| Capitais | B – Sem vetores | 0,133 | 7,14 |
| Capitais | C – Monotônico | 0,131 | 6,98 |
| Cidades | A – Original | 0,074 | 5,44 |
| Cidades | B – Sem vetores | 0,010 | 5,55 |
| Cidades | C – Monotônico | −0,037 | 5,60 |

_Desempenho das versões do teste M4 (validação cruzada; `saida_teste_m4/M4_T2_validacao.csv`)._

| Recorte | A – Original | B – Sem vetores | C – Monotônico | D – Vetores congelados | E – Ondas de calor congeladas | Contribuição dos vetores | Contribuição das ondas de calor |
|---|---|---|---|---|---|---|---|
| País | +3,49 | +5,49 | −1,68 | +3,23 | +2,27 | +0,26 (−0,48 a +0,60) | +1,22 (−0,26 a +3,04) |
| Capitais | +2,82 | +5,94 | −1,73 | +2,46 (n.s.) | +2,09 (n.s.) | +0,36 (−0,36 a +0,53) | +0,73 (−0,87 a +3,77) |
| Cidades | +4,74 | +5,64 | +0,04 | +2,95 | +3,87 | +1,79 (+0,15 a +1,55) | +0,87 (+0,25 a +2,58) |

_Variação média prevista para a Sub-Saharan Africa no cenário 3.0C, em anos. "n.s." indica que o intervalo de 90% inclui o zero (`saida_teste_m4/M4_T4_regiao_foco_cenario_max.csv`)._

**Leitura.**
- **País:** a versão original prevê +3,49 anos para a região. Sem os vetores, o valor fica em +5,49; com a restrição monotônica, em −1,68. A mudança nos vetores responde por +0,26 ano (7% do total) e a mudança nas ondas de calor por +1,22 ano (35% do total).
- **Capitais:** a versão original prevê +2,82 anos para a região. Sem os vetores, o valor fica em +5,94; com a restrição monotônica, em −1,73. A mudança nos vetores responde por +0,36 ano (13% do total) e a mudança nas ondas de calor por +0,73 ano (26% do total).
- **Cidades:** a versão original prevê +4,74 anos para a região. Sem os vetores, o valor fica em +5,64; com a restrição monotônica, em +0,04. A mudança nos vetores responde por +1,79 ano (38% do total) e a mudança nas ondas de calor por +0,87 ano (18% do total).

![Vetores](saida_teste_m4/M4_F1_vetores_hist_vs_variacao.png)
_Valor histórico × variação com o aquecimento dos dias favoráveis à malária e às arboviroses, por cidade._

![Região em foco](saida_teste_m4/M4_F3_regiao_foco_versoes.png)
_Variação prevista para a Sub-Saharan Africa nas quatro versões, com intervalo de 90%._

![Contribuições](saida_teste_m4/M4_F4_contribuicoes.png)
_Contribuição da mudança nos vetores (A − D) e nas ondas de calor (A − E) para a variação de cada região no cenário 3.0C._

![Dependência parcial](saida_teste_m4/M4_F5_dependencia_parcial_malaria.png)
_Expectativa prevista pelo modelo A conforme os dias favoráveis à malária._
