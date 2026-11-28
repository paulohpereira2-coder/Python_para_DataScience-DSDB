"""
2 - Tuplas -Tuple - Ex 3: Imutabilidade
Ex 8: Tuplas imutabilidade
"""

produto = (101,"Notebook",3500.00)

produto[2] = 4000.00


# É apresentado o erro abaixo quando executamos o script, pois a 
# tupla é imutável

# PS C:\Users\23079841867\Desktop\Python_para_DataScience-DSDB_2\AUla_3> python Exemplo_9.py                           
# Traceback (most recent call last):
#   File "C:\Users\23079841867\Desktop\Python_para_DataScience-DSDB_2\AUla_3\Exemplo_9.py", line 8, in <module>
#     produto[2] = 4000.00
#     ~~~~~~~^^^
# TypeError: 'tuple' object does not support item assignment