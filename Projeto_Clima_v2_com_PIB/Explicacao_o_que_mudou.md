# **O que mudou em relação ao Projeto\_Clima\_v2**

## **Resumo**

O **código do notebook v2 não foi alterado.** A diferença está nos dados de entrada. Na execução anterior, o download do PIB per capita do Banco Mundial falhou: a seção 4 do PDF mostra `pib_pc_ppc -> falhou (ReadTimeout)`. Por isso o modelo foi treinado **sem o PIB**, com 21 variáveis em vez de 22\. O notebook não interrompe a execução quando um download falha: ele pula o indicador e segue.

Nesta versão, os 4 indicadores do Banco Mundial foram salvos em `dados_complementares/`. O notebook os lê de lá (`-> arquivo local`), sem depender da internet, e o resultado se repete em qualquer máquina.

|  | Projeto\_Clima\_v2 (anterior) | Projeto\_Clima\_v2\_com\_PIB (esta) |
| :---- | :---- | :---- |
| PIB per capita (`log_pib_pc_ppc`) | Faltou (ReadTimeout) | Incluído |
| Variáveis no treino | 139 países × 21 | 139 países × 22 |
| Modelo escolhido | Ridge | Ridge |
| R² (validação cruzada) | 0,796 | 0,800 |
| MAE (validação cruzada) | 3,16 anos | 3,09 anos |

Os Δ por região mudam pouco (0,1 a 0,3 ano), sem mudar de sinal. A conclusão continua a mesma: a riqueza explica quase toda a diferença entre países, e os Δ dos cenários são menores que o erro do modelo.

---

## **Arquivos**

### **`Modelo_Preditivo_Clima_ExpectativaVida_v2.ipynb`**

* **Código:** idêntico ao enviado pelo grupo. Nenhuma célula foi alterada.  
* **O que mudou:** foi executado de novo, do início ao fim, com os dados de `dados_complementares/`. As saídas salvas no notebook agora mostram:  
  * seção 4: os 4 indicadores lidos como `arquivo local`;  
  * seção 5: `139 países × 22 variáveis`;  
  * seções 7 e 8: R² 0,800 e MAE 3,09 (Ridge);  
  * seção 9: os Δ por região recalculados (tabela abaixo).  
* **Como rodar:** deixe a pasta `dados_complementares/` ao lado do notebook, junto com `Riscos_Climaticos_Mundial.xlsx` e `Expectativa_Vida.xlsx`, e use Kernel → Restart & Run All.

### **`Modelo_Preditivo_Clima_ExpectativaVida_v2.pdf`**

* Substitui o PDF anterior (R² 0,796, sem o PIB).  
* É a exportação da execução descrita acima.  
* Onde conferir: seção 5 (`22 variáveis`) e o fim da seção 8 (`Métricas (validação cruzada): {'R²': 0.8, 'MAE (anos)': 3.09}`).

### **`dados_complementares/` (arquivo novo, 4 arquivos)**

São os indicadores do Banco Mundial que o notebook já usava. Antes eles eram baixados pela API a cada execução; agora ficam salvos no formato que a seção 4 do notebook lê (`<código>.xlsx`, aba `Data`, uma coluna por ano de 1995 a 2014).

| Arquivo | Indicador | Variável no modelo |
| :---- | :---- | :---- |
| `NY.GDP.PCAP.PP.KD.xlsx` | PIB per capita, PPC (US\$ constantes) | `log_pib_pc_ppc` |
| `SH.XPD.CHEX.GD.ZS.xlsx` | Gasto corrente com saúde (% do PIB) | `gasto_saude_pct_pib` |
| `SH.H2O.BASW.ZS.xlsx` | Acesso básico a água potável (% da população) | `agua_potavel_pct` |
| `SP.URB.TOTL.IN.ZS.xlsx` | População urbana (% do total) | `pop_urbana_pct` |

Observação: o gasto com saúde e a água potável só existem no Banco Mundial a partir de 2000\. A média usa os anos disponíveis, igual ao que acontecia no download pela API.

### **`previsoes_knime.xlsx`**

* **Correção do KNIME** apontada na pauta ("Gráfico do KNIME"). Na versão anterior, o Excel saía com **uma única coluna**, `Mean(expectativa_prevista)`, que é a média dos 4 cenários juntos e não permite compará-los.  
* **Causa:** o nó Pivot já estava configurado com `scenario` em *Pivots*, mas o Excel Writer estava ligado à **2ª saída** do Pivot ("Group totals"), em vez da 1ª ("Pivot table").  
* **Correção:** a ligação do Excel Writer passou para a 1ª saída do Pivot. Nenhum nó foi alterado.  
* **Resultado:** 139 países × 7 colunas: `country`, `Country Code`, `Region` e uma coluna por cenário (`1995 - 2014`, `1.5C`, `2.0C` e `3.0C`, com o sufixo `+Mean(expectativa_prevista)`).  
* Usa o modelo desta versão (com o PIB).

### **`previsoes_pivot.xlsx`**

Arquivo gerado pelo próprio notebook v2 (seção 10). Não é novo: é a saída desta execução. Abas:

* **Previsões por país:** expectativa prevista em cada cenário.  
* **Δ por região:** variação média em relação ao histórico.  
* **Incerteza (bootstrap):** intervalos do Δ. Se o intervalo cruza o zero, o efeito não é confiável.  
* **Validação:** R² e MAE de todos os modelos testados.

---

## **Δ por região (anos de vida em relação ao clima histórico)**

| Região | \+1,5 °C antes | \+1,5 °C agora | \+3,0 °C antes | \+3,0 °C agora |
| :---- | :---- | :---- | :---- | :---- |
| Leste Asiático e Pacífico | \+1,32 | \+1,48 | \+2,09 | \+2,17 |
| Europa e Ásia Central | \+0,76 | \+0,93 | \+0,45 | \+0,72 |
| América Latina e Caribe | −0,46 | −0,63 | −0,05 | −0,15 |
| Oriente Médio e Norte da África | \+0,36 | \+0,44 | \+0,16 | \+0,38 |
| América do Norte | −0,32 | −0,40 | −0,41 | −0,46 |
| Sul da Ásia | \+0,98 | \+0,95 | \+1,61 | \+1,54 |
| África Subsaariana | \+1,02 | \+1,10 | \+1,46 | \+1,59 |

---

## **O que não mudou**

* Os dados de clima continuam com os problemas que a Sprint 3 vai corrigir: o código −9999 em `drought_days` e as variáveis `Twb31_days` e `landsliderisk_days`, que ainda estão no modelo.  
* Por isso estes resultados **continuam provisórios**, como diz a pauta. A base corrigida da Sprint 3 (`sprint3/base_preprocessada_pais.csv`) é que vai ser usada no M0.  
* O notebook de capitais (`Modelo_Capitais_Clima_ExpectativaVida.ipynb`) não foi alterado nem executado.

&nbsp;