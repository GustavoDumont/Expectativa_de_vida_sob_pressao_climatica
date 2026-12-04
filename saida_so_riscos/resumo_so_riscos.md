
### Análise complementar: modelo apenas com riscos climáticos

Para medir quanto os riscos climáticos, sozinhos, se relacionam com a expectativa de vida, foi treinado um modelo usando **apenas as duas bases do projeto** (notebook `02_Modelo_So_Riscos_Climaticos.ipynb`), em três recortes (país, capitais e todas as cidades). Uma segunda versão acrescenta a faixa de renda da própria base de clima, só para comparação. A validação é cruzada (5 grupos × 3 repetições; em cidades, por país).

| Recorte | n | Só riscos: modelo | Só riscos: R² | Só riscos: MAE (anos) | Riscos + renda: modelo | Riscos + renda: R² | Riscos + renda: MAE (anos) |
|---|---|---|---|---|---|---|---|
| País | 139 | Random Forest | 0,34 | 6,31 | Ridge | 0,70 | 3,96 |
| Capitais | 130 | Random Forest | 0,25 | 6,55 | Ridge | 0,69 | 3,97 |
| Cidades | 991 | Random Forest | 0,07 | 5,44 | Ridge | 0,55 | 3,66 |

**Leitura dos resultados**
- R² é a parte das diferenças de expectativa de vida que o modelo explica (0 a 1); MAE é o erro médio, em anos.
- As variáveis climáticas mais importantes foram: arbovirus_days, malaria_days, Tmax95pctl_days, pr90pctl_days.
- Variáveis com efeito **positivo** (mais risco, mais anos de vida), o que indica associação com outros fatores e não efeito causal: arbovirus_days, drought_days, heatwave_count, heatwave_duration, pr_highest.
- Variação média prevista para o conjunto (V1, Δ em anos e se o intervalo de 90% exclui o zero): País 1.5C: 0,00 (não (cruza zero)); País 2.0C: 0,01 (não (cruza zero)); País 3.0C: 0,21 (não (cruza zero)); Capitais 1.5C: -0,10 (não (cruza zero)); Capitais 2.0C: -0,10 (não (cruza zero)); Capitais 3.0C: -0,08 (não (cruza zero)); Cidades 1.5C: 0,26 (sim); Cidades 2.0C: 0,45 (sim); Cidades 3.0C: 0,82 (sim).
- A inclusão da faixa de renda aumenta muito o R² nos três recortes, indicando que boa parte da relação entre clima e expectativa de vida reflete diferenças de riqueza entre os países.

**Limitações:** o modelo compara lugares diferentes no mesmo período (associação, não causa); em *Cidades* todas as cidades de um país recebem a mesma expectativa de vida nacional; os cenários são níveis de aquecimento, não anos.

![R² por recorte](saida_so_riscos/G1_r2_por_recorte.png)
![Importância](saida_so_riscos/G2_importancia_e_direcao.png)
![Δ por região](saida_so_riscos/G3_delta_regioes_so_riscos.png)
