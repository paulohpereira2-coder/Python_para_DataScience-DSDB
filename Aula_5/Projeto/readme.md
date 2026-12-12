
Analise detalhada para empresa S&M Analytics.


Análise e interpretação dos resultados
Com base nos resultados apresentados na dashboard, respondam às
seguintes perguntas:

1. Qual cluster apresenta a maior concentração de máquinas
defeituosas?
O Cluster 1 apresenta a maior concentração de máquinas defeituosas: no gráfico "Quantidade de máquinas defeituosas e não defeituosas por cluster", ele concentra 24 registros com status Defeituosa e 0 com status Não defeituosa, superando o Cluster 2 que registra apenas 1 ocorrência defeituosa e o Cluster 0 que apresenta 0 registros defeituosos.

2. Quais características operacionais são predominantes nesse
grupo?
O cluster 1 que apresentou maior volume de máquinas defeituosas, apresenta como caracterítica maior temperatura e maior vibração.
Onde podemos no print abaixo.![alt text](image.png)

3. Existem máquinas não defeituosas com comportamento
semelhante ao das máquinas defeituosas? Justifiquem.
Ao analisar o gráfico de dispersão, podemos idenficar alguns pontos próximos ou no limite de fronteira, 
conseguimos até identificar um caso "M41" possui alta vibração, mas possui ainda tem a temperatura baixa mais baixa e por esse motivo 
não entra no K1.

4. Alterar o número de clusters melhora a interpretação dos dados?
Comparem os resultados para K = 2, K = 3 e K = 4.
Não necessáriamente:
Ao selecionar K=2 podemos ver que os grupos ficam muito misturados, dificultando a visão de separação das característcas do K1 e K2 logo essa analise acaba sendo generalista.
Ao selecionar K=4 podemos ver que os grupos também ficam misturados, mas principalmemte K3 e K0. Não traz características útéis que justifique mais um grupo.
Ao selecionar K=3 podemos idenficar claramente os grupos por suas caracteristica relacionadas a temperatura e vibração, ainda que tenham casos próximo da fronteira do grupos.

5. Como os agrupamentos obtidos podem auxiliar a empresa na elaboração de uma estratégia de manutenção preditiva?
Entendo que na identificação preditiva das máquinas que estão em transição, que podem começar a apresentar alta temperatura e alta vibração.