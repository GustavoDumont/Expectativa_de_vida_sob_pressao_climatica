
#### Teste T7: vulnerabilidade (clima × renda)

O teste T1 mostrou que a malária só se associa a menor expectativa de vida nos países mais pobres. O notebook `06_Teste_T7_Vulnerabilidade_Clima_Renda.ipynb` verifica se o mesmo risco climático pesa mais onde há menos renda. Um modelo linear explica a expectativa de vida pela faixa de renda, por 4 riscos climáticos (malaria_days, arbovirus_days, indice_calor, pr90pctl_days) e pela interação entre cada risco e a vulnerabilidade do país (1 na renda baixa, 0 na renda alta). Uma segunda versão impede que qualquer risco aumente a expectativa de vida em qualquer faixa (sinais restritos).

| Modelo | R² | MAE (anos) | M2 melhor que M1 |
|---|---|---|---|
| M0 – Só renda | 0,683 | 4,04 |  |
| M1 – Renda + clima | 0,702 | 3,92 |  |
| M2 – Renda + clima + interação | 0,714 | 3,89 | 58% das rodadas |
| M3 – Interação com sinais restritos | 0,715 | 3,83 |  |

_Validação cruzada 5 × 10 dos modelos (`saida_teste_t7/T7_T2_validacao_modelos.csv`)._

| Risco | 1 DP equivale a | Baixa | Média-baixa | Média-alta | Alta |
|---|---|---|---|---|---|
| arbovirus_days | 77,5 | +0,89 | +1,20 | +1,56* | +1,83* |
| indice_calor | 0,8 | −1,22 | −1,06* | −0,84* | −0,60* |
| malaria_days | 113,6 | −3,44* | −2,88* | −2,29* | −1,72* |
| pr90pctl_days | 16,2 | −1,97* | −1,18* | −0,36 | +0,52 |

_Efeito, em anos de expectativa de vida, de um aumento de 1 desvio-padrão em cada risco, por faixa de renda (modelo com interação). \* = intervalo de 90% não inclui o zero (`saida_teste_t7/T7_T3_efeito_por_faixa.csv`)._

| Modelo | Faixa de renda | Δ (anos) | IC 5% | IC 95% | Confiável? |
|---|---|---|---|---|---|
| M2 – Renda + clima + interação | Baixa | −0,17 | −0,85 | 0,57 | não (cruza zero) |
| M2 – Renda + clima + interação | Média-baixa | 0,42 | −0,00 | 0,86 | não (cruza zero) |
| M2 – Renda + clima + interação | Média-alta | 0,33 | −0,02 | 0,65 | não (cruza zero) |
| M2 – Renda + clima + interação | Alta | 0,27 | −0,09 | 0,55 | não (cruza zero) |
| M3 – Interação com sinais restritos | Baixa | −0,36 | −0,79 | −0,00 | não (cruza zero) |
| M3 – Interação com sinais restritos | Média-baixa | 0,04 | −0,21 | 0,30 | não (cruza zero) |
| M3 – Interação com sinais restritos | Média-alta | −0,12 | −0,27 | −0,01 | sim |
| M3 – Interação com sinais restritos | Alta | −0,07 | −0,29 | 0,01 | não (cruza zero) |

_Variação prevista da expectativa de vida em 3.0C, por faixa de renda (`saida_teste_t7/T7_T4_projecao_por_faixa_e_regiao.csv`)._

**Leitura.**
- **Validação:** a renda sozinha tem R² de 0,68; somando os riscos, 0,70; com a interação, 0,71 (58% das rodadas com erro menor que sem a interação); com sinais restritos, 0,71.
- **malaria_days** (+1 desvio-padrão ≈ 113,6): −3,44 ano na renda baixa (confiável) e −1,72 na renda alta (confiável).
- **arbovirus_days** (+1 desvio-padrão ≈ 77,5): +0,89 ano na renda baixa (não confiável) e +1,83 na renda alta (confiável).
- **indice_calor** (+1 desvio-padrão ≈ 0,8): −1,22 ano na renda baixa (não confiável) e −0,60 na renda alta (confiável).
- **pr90pctl_days** (+1 desvio-padrão ≈ 16,2): −1,97 ano na renda baixa (confiável) e +0,52 na renda alta (não confiável).
- **Projeção em 3.0C (M2 – Renda + clima + interação):** Baixa: −0,17 (−0,85 a 0,57); Média-baixa: +0,42 (−0,00 a 0,86); Média-alta: +0,33 (−0,02 a 0,65); Alta: +0,27 (−0,09 a 0,55).
- **Projeção em 3.0C (M3 – Interação com sinais restritos):** Baixa: −0,36 (−0,79 a −0,00); Média-baixa: +0,04 (−0,21 a 0,30); Média-alta: −0,12 (−0,27 a −0,01); Alta: −0,07 (−0,29 a 0,01).
- **Países com maior perda prevista (M3 – Interação com sinais restritos):** Malawi (−2,86), Yemen (−2,62), Mauritania (−2,15), Sudan (−1,81), Zambia (−1,38), Pakistan (−1,35), Cameroon (−1,26), Mozambique (−1,08).

![Correlação por faixa](saida_teste_t7/T7_F1_correlacao_por_faixa.png)
_Correlação de cada risco com a expectativa de vida dentro de cada faixa de renda, com intervalo de 90%._

![Efeito por faixa](saida_teste_t7/T7_F2_efeito_por_faixa.png)
_Efeito de +1 desvio-padrão de cada risco na expectativa de vida, por faixa de renda._

![Projeção por faixa](saida_teste_t7/T7_F3_projecao_por_faixa.png)
_Variação prevista da expectativa de vida por faixa de renda e cenário._

![Contribuição](saida_teste_t7/T7_F4_contribuicao_por_risco.png)
_Contribuição de cada risco para a variação prevista em 3.0C, por faixa de renda._

![Mapa](saida_teste_t7/T7_F5_mapa_vulnerabilidade.png)
_Variação prevista por cidade em 3.0C (modelo com sinais restritos)._
