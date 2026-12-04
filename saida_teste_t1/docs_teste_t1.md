
#### Teste T1: o clima explica algo além da renda?

Os modelos anteriores mostraram que a faixa de renda explica muito mais a expectativa de vida do que os riscos climáticos, e que algumas variáveis climáticas aparecem com sinal invertido (mais risco associado a mais anos de vida). O notebook `04_Teste_T1_Clima_Alem_da_Renda.ipynb` separa os dois efeitos: primeiro retira da expectativa de vida a parte explicada pela renda e depois verifica, com validação cruzada, quanto o clima explica do que sobra (o resíduo). Também compara as correlações de cada risco com a expectativa de vida antes e depois de comparar apenas países da mesma faixa de renda.

| Risco | ρ bruto | ρ dentro da renda | ρ dentro da renda e da região | Leitura |
|---|---|---|---|---|
| Tmax95pctl_days | +0,26 | +0,15 | −0,07 | continua invertido dentro da renda |
| arbovirus_days | −0,33 | −0,15 | −0,03 | associação negativa se mantém |
| drought_days | +0,04 | +0,15 | −0,05 | inverte dentro da renda |
| heatwave_count | +0,27 | +0,18 | −0,08 | continua invertido dentro da renda |
| heatwave_duration | +0,25 | +0,25 | −0,01 | continua invertido dentro da renda |
| malaria_days | −0,38 | −0,24 | −0,04 | associação negativa se mantém |
| pr90pctl_days | −0,11 | −0,14 | +0,05 | associação negativa se mantém |
| pr_highest | −0,06 | +0,06 | +0,09 | fraca |
| indice_calor | −0,33 | −0,12 | −0,15 | associação negativa se mantém |

_Correlação de Spearman de cada risco com a expectativa de vida (País): todos os países, dentro da mesma faixa de renda e dentro da mesma faixa de renda e região (`saida_teste_t1/T1_T1_sinais_bruto_vs_dentro_da_renda.csv`)._

| Recorte | Modelo do clima | R² só controle | R² controle + clima | Ganho do clima (R²) | R² do resíduo |
|---|---|---|---|---|---|
| País | Ridge | 0,683 | 0,699 | 0,017 | 0,009 |
| País | Random Forest | 0,683 | 0,711 | 0,028 | 0,048 |
| País | GB monotônico | 0,683 | 0,678 | −0,005 | −0,069 |
| Capitais | Ridge | 0,659 | 0,686 | 0,027 | 0,003 |
| Capitais | Random Forest | 0,659 | 0,684 | 0,025 | −0,028 |
| Capitais | GB monotônico | 0,659 | 0,640 | −0,019 | −0,179 |
| Cidades | Ridge | 0,500 | 0,530 | 0,030 | −0,232 |
| Cidades | Random Forest | 0,500 | 0,468 | −0,032 | −0,404 |
| Cidades | GB monotônico | 0,500 | 0,459 | −0,041 | −0,449 |

_Quanto o clima explica além da faixa de renda (validação cruzada; `saida_teste_t1/T1_T3_clima_alem_da_renda.csv`)._

**Leitura.**
- **País:** a renda sozinha explica 0,68 (R²). Somando o clima (Ridge), o R² vai a 0,70, um ganho de +0,02; o clima explica 0,01 do que a renda deixa sem explicar e −0,08 do que sobra depois de renda e região. O teste de permutação indica que esse resultado dificilmente é acaso (p = 0,032).
- **Capitais:** a renda sozinha explica 0,66 (R²). Somando o clima (Ridge), o R² vai a 0,69, um ganho de +0,03; o clima explica 0,00 do que a renda deixa sem explicar e −0,11 do que sobra depois de renda e região. O teste de permutação indica que esse resultado dificilmente é acaso (p = 0,032).
- **Cidades:** a renda sozinha explica 0,50 (R²). Somando o clima (Ridge), o R² vai a 0,53, um ganho de +0,03; o clima explica −0,23 do que a renda deixa sem explicar e −0,22 do que sobra depois de renda e região.
- **Sinais (País):** invertidos só por causa da renda: nenhum; continuam invertidos mesmo comparando países da mesma faixa: Tmax95pctl_days, heatwave_count, heatwave_duration; associação negativa que se mantém: arbovirus_days, malaria_days, pr90pctl_days, indice_calor; associação que desaparece dentro da renda: nenhuma.
- **Projeção (País, Melhor ajuste):** Δ médio em 3.0C de +1,53 ano (IC 90%: 0,03 a 3,44; confiável).
- **Projeção (País, Monotônico):** Δ médio em 3.0C de −1,08 ano (IC 90%: −2,70 a −0,85; confiável).
- **Projeção (Capitais, Melhor ajuste):** Δ médio em 3.0C de +1,22 ano (IC 90%: −0,15 a 3,08; não se distingue de zero).
- **Projeção (Capitais, Monotônico):** Δ médio em 3.0C de −1,08 ano (IC 90%: −2,95 a −1,08; confiável).
- **Projeção (Cidades, Melhor ajuste):** Δ médio em 3.0C de +1,40 ano (IC 90%: 0,81 a 2,26; confiável).
- **Projeção (Cidades, Monotônico):** Δ médio em 3.0C de −0,93 ano (IC 90%: −2,04 a −0,37; confiável).

![Sinais](saida_teste_t1/T1_F1_sinais_dentro_da_renda.png)
_Correlação de cada risco com a expectativa de vida antes e depois de controlar a renda e dentro de cada faixa de renda._

![Resíduo](saida_teste_t1/T1_F2_r2_residuo.png)
_Parte do resíduo (o que a renda não explica) que o clima consegue explicar._

![Permutação](saida_teste_t1/T1_F3_permutacao.png)
_Teste de permutação: R² do resíduo com o clima real e com o clima embaralhado entre países._

![Projeção](saida_teste_t1/T1_F4_delta_clima_alem_da_renda.png)
_Variação prevista da expectativa de vida em 3.0C usando apenas o efeito do clima que não se confunde com a renda._
