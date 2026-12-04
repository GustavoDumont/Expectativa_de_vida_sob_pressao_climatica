
#### Teste T2: validação por região

O teste T1 mostrou que a pequena parte que o clima explica além da renda desaparece quando a região é considerada. Para verificar se o modelo aprende um efeito do clima ou apenas reconhece regiões, o notebook `05_Teste_T2_Validacao_por_Regiao.ipynb` compara a validação usual (países sorteados) com uma validação em que cada uma das 7 regiões fica de fora do treino e é prevista pelo modelo treinado nas outras 6. Também verifica se um classificador consegue identificar a região de cada país usando apenas os riscos climáticos.

| Recorte | Versão | Modelo | R² aleatória | R² por região | Queda de R² |
|---|---|---|---|---|---|
| País | Só renda | Ridge | 0,683 | 0,361 | 0,323 |
| País | Só renda | Random Forest | 0,682 | 0,318 | 0,364 |
| País | Só região | Ridge | 0,694 | — | — |
| País | Só região | Random Forest | 0,690 | — | — |
| País | Só riscos | Ridge | −0,054 | −0,822 | 0,767 |
| País | Só riscos | Random Forest | 0,338 | −0,521 | 0,859 |
| País | Riscos + renda | Ridge | 0,696 | 0,349 | 0,347 |
| País | Riscos + renda | Random Forest | 0,711 | 0,242 | 0,469 |
| Capitais | Só renda | Ridge | 0,660 | 0,322 | 0,337 |
| Capitais | Só renda | Random Forest | 0,659 | 0,272 | 0,387 |
| Capitais | Só região | Ridge | 0,683 | — | — |
| Capitais | Só região | Random Forest | 0,667 | — | — |
| Capitais | Só riscos | Ridge | −0,099 | −0,781 | 0,682 |
| Capitais | Só riscos | Random Forest | 0,253 | −0,673 | 0,925 |
| Capitais | Riscos + renda | Ridge | 0,686 | 0,322 | 0,364 |
| Capitais | Riscos + renda | Random Forest | 0,698 | 0,183 | 0,515 |
| Cidades | Só renda | Ridge | 0,501 | 0,481 | 0,020 |
| Cidades | Só renda | Random Forest | 0,499 | 0,481 | 0,018 |
| Cidades | Só região | Ridge | 0,607 | — | — |
| Cidades | Só região | Random Forest | 0,616 | — | — |
| Cidades | Só riscos | Ridge | −0,060 | −0,377 | 0,316 |
| Cidades | Só riscos | Random Forest | 0,074 | −0,220 | 0,294 |
| Cidades | Riscos + renda | Ridge | 0,546 | 0,453 | 0,094 |
| Cidades | Riscos + renda | Random Forest | 0,433 | 0,314 | 0,119 |

_R² na validação aleatória e na validação por região (`saida_teste_t2/T2_T1_validacao_aleatoria_vs_regiao.csv`). "Só região" não pode ser avaliada por região, porque a região deixada de fora nunca aparece no treino._

| Recorte | Acurácia (só clima) | Acerto do acaso (maior região) | Vezes melhor que o acaso |
|---|---|---|---|
| País | 0,64 | 0,28 | 2,27 |
| Capitais | 0,61 | 0,28 | 2,16 |
| Cidades | 0,46 | 0,26 | 1,79 |

_Acerto de um classificador que tenta adivinhar a região usando apenas os riscos climáticos (`saida_teste_t2/T2_T3_classificador_regiao.csv`)._

**Leitura.**
- **País:** o melhor modelo só com riscos (Random Forest) tem R² de 0,34 na validação aleatória e −0,52 na validação por região, ou seja, não consegue prever uma região que não viu: o que ele aprende do clima depende de reconhecer a região. A região sozinha explica 0,69. Dentro de cada região, a ordem prevista tem ρ médio de −0,10. Somar o clima à renda muda o R² em +0,03 na validação aleatória e em −0,01 na validação por região. Só com o clima, um classificador acerta a região em 64% dos casos, 2,3 vezes o acerto do acaso (28%).
- **Capitais:** o melhor modelo só com riscos (Random Forest) tem R² de 0,25 na validação aleatória e −0,67 na validação por região, ou seja, não consegue prever uma região que não viu: o que ele aprende do clima depende de reconhecer a região. A região sozinha explica 0,68. Dentro de cada região, a ordem prevista tem ρ médio de −0,02. Somar o clima à renda muda o R² em +0,04 na validação aleatória e em +0,00 na validação por região. Só com o clima, um classificador acerta a região em 62% dos casos, 2,2 vezes o acerto do acaso (28%).
- **Cidades:** o melhor modelo só com riscos (Random Forest) tem R² de 0,07 na validação aleatória e −0,22 na validação por região, ou seja, não consegue prever uma região que não viu: o que ele aprende do clima depende de reconhecer a região. A região sozinha explica 0,61. Dentro de cada região, a ordem prevista tem ρ médio de 0,12. Somar o clima à renda muda o R² em +0,05 na validação aleatória e em −0,03 na validação por região. Só com o clima, um classificador acerta a região em 46% dos casos, 1,8 vezes o acerto do acaso (26%).

![Aleatória × por região](saida_teste_t2/T2_F1_aleatoria_vs_regiao.png)
_R² na validação aleatória e na validação por região, para cada versão do modelo. A linha tracejada mostra quanto a região sozinha explica._

![Detalhe por região](saida_teste_t2/T2_F2_detalhe_por_regiao.png)
_Viés e ordenação dos países dentro de cada região quando ela fica de fora do treino._

![Previsto × real](saida_teste_t2/T2_F3_previsto_vs_real_por_regiao.png)
_Expectativa de vida prevista para cada país quando a sua região não foi vista no treino._

![Clima identifica a região](saida_teste_t2/T2_F4_clima_identifica_regiao.png)
_Matriz de confusão do classificador de região baseado só no clima._
