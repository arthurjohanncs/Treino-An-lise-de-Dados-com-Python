import pandas as pd


tabela = pd.read_csv('clientes_banco.csv')

from IPython.display import display

display(tabela)

tabela = tabela.dropna()
display(tabela.info())
display(tabela.describe().round(1))
