
#### Modelo final consolidado

Os testes M4 e T1 mostraram que o sinal das projeções dependia do algoritmo e que três variáveis climáticas tinham sinal invertido (heatwave_count, heatwave_duration e Tmax95pctl_days), por refletirem o tipo de clima de cada região e não o perigo do calor. O notebook `07_Modelo_Final_Consolidado.ipynb` remove essas três variáveis e compara quatro algoritmos com as 6 variáveis restantes (arbovirus_days, drought_days, malaria_days, pr90pctl_days, pr_highest, indice_calor): Ridge livre, Ridge com sinais restritos, Random Forest monotônico e Gradient Boosting monotônico. Nos três últimos, nenhum risco pode aumentar a expectativa de vida. Dois modelos com as 9 variáveis anteriores são mantidos como referência.

| Modelo | V1 – Só riscos | V2 – Riscos + renda |
|---|---|---|
| Ridge livre (9 var.) | −0,054 | 0,696 |
| RF livre (9 var.) | 0,333 | 0,710 |
| Ridge livre | 0,041 | 0,692 |
| Ridge com sinais | 0,049 | 0,696 |
| RF monotônico | 0,231 | 0,708 |
| GB monotônico | 0,221 | 0,694 |

_R² na validação cruzada (País; `saida_modelo_final/FIN_T1_validacao.csv`)._

| Recorte | Versão | Δ Ridge livre (9 var.) | Δ mín. restritos | Δ máx. restritos | Restritos concordam? |
|---|---|---|---|---|---|
| Capitais | V1 – Só riscos | +4,29 | −1,61 | −0,96 | sim – perda |
| Capitais | V2 – Riscos + renda | +1,77 | −0,70 | −0,40 | sim – perda |
| Cidades | V1 – Só riscos | +2,68 | −0,97 | −0,70 | sim – perda |
| Cidades | V2 – Riscos + renda | +1,33 | −0,32 | −0,19 | sim – perda |
| País | V1 – Só riscos | +4,09 | −1,80 | −1,03 | sim – perda |
| País | V2 – Riscos + renda | +2,13 | −0,55 | −0,39 | sim – perda |

_Variação média prevista em 3.0C para o conjunto das unidades: referência com 9 variáveis × faixa entre os três modelos restritos (`saida_modelo_final/FIN_T3_concordancia_de_sinal.csv`)._

**Modelo escolhido: Ridge com sinais** (País, V2 – Riscos + renda).

| Região | Δ (mediana) | IC 5% | IC 95% | Mín. entre restritos | Máx. entre restritos |
|---|---|---|---|---|---|
| East Asia & Pacific | −0,28 | −0,45 | −0,08 | −0,61 | −0,28 |
| Europe & Central Asia | −0,38 | −0,52 | −0,23 | −1,21 | −0,38 |
| Latin America & Caribbean | −0,27 | −0,41 | −0,15 | −0,27 | +0,07 |
| Middle East & North Africa | −0,77 | −1,16 | −0,25 | −1,06 | −0,31 |
| North America | −0,47 | −0,67 | −0,27 | −1,16 | −0,47 |
| South Asia | −0,22 | −0,37 | −0,09 | −0,22 | +0,20 |
| Sub-Saharan Africa | −0,42 | −0,66 | −0,21 | −0,42 | −0,23 |
| Todas | −0,41 | −0,62 | −0,21 | −0,55 | −0,39 |

_Variação prevista da expectativa de vida em 3.0C pelo modelo final, com intervalo de 90% e faixa entre os modelos restritos (`saida_modelo_final/FIN_T4_projecao_modelo_final.csv`)._

**Leitura.**
- **País, V1 – Só riscos:** os três modelos restritos concordam no sinal em 7 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 4 deles. No total, preveem de −1,80 a −1,03 ano em 3.0C, contra +4,09 do Ridge livre com as 9 variáveis.
- **País, V2 – Riscos + renda:** os três modelos restritos concordam no sinal em 6 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 4 deles. No total, preveem de −0,55 a −0,39 ano em 3.0C, contra +2,13 do Ridge livre com as 9 variáveis.
- **Capitais, V1 – Só riscos:** os três modelos restritos concordam no sinal em 7 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 5 deles. No total, preveem de −1,61 a −0,96 ano em 3.0C, contra +4,29 do Ridge livre com as 9 variáveis.
- **Capitais, V2 – Riscos + renda:** os três modelos restritos concordam no sinal em 7 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 4 deles. No total, preveem de −0,70 a −0,40 ano em 3.0C, contra +1,77 do Ridge livre com as 9 variáveis.
- **Cidades, V1 – Só riscos:** os três modelos restritos concordam no sinal em 8 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 6 deles. No total, preveem de −0,97 a −0,70 ano em 3.0C, contra +2,68 do Ridge livre com as 9 variáveis.
- **Cidades, V2 – Riscos + renda:** os três modelos restritos concordam no sinal em 7 de 8 grupos (7 regiões + total), com intervalo confiável nos três em 5 deles. No total, preveem de −0,32 a −0,19 ano em 3.0C, contra +1,33 do Ridge livre com as 9 variáveis.
- **Modelo final (Ridge com sinais, País, V2 – Riscos + renda):** R² de 0,70 e erro médio de 3,84 anos, contra R² de 0,70 do Ridge livre com as 9 variáveis e 0,69 do Ridge livre sem as variáveis invertidas. Variação média em 3.0C: −0,41 ano (IC 90%: −0,62 a −0,21; confiável).
- **Regiões com perda confiável:** Middle East & North Africa (−0,77), North America (−0,47), Sub-Saharan Africa (−0,42), Europe & Central Asia (−0,38), East Asia & Pacific (−0,28), Latin America & Caribbean (−0,27), South Asia (−0,22). **Regiões com ganho confiável:** nenhuma.

![Validação](saida_modelo_final/FIN_F1_validacao.png)
_R² de cada modelo e versão, por recorte._

![Concordância](saida_modelo_final/FIN_F2_concordancia_V2.png)
_Variação prevista em 3.0C por região e modelo (versão com renda). À esquerda da linha, os modelos de referência com as 9 variáveis. \* = intervalo de 90% não inclui o zero._

![Modelo final](saida_modelo_final/FIN_F3_modelo_final.png)
_Projeção do modelo final por região e por cenário, comparada com a referência._

![Importância](saida_modelo_final/FIN_F4_importancia_modelo_final.png)
_Importância das variáveis no modelo final._
