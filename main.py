import pandas as pd
from config import PASTAS
import analise.frequencia as frequencias
import analise.cruzadas as cruzadas
import analise.graficos_setor as graficos_setor
import analise.graficos_barra as graficos_barra
import analise.graficos_linha as graficos_linha
import analise.posicao as posicao
import analise.dispersao as dispersao
import analise.boxplot as boxplot
import os

for pasta in PASTAS.values():
    os.makedirs(pasta, exist_ok=True)

df = pd.read_excel('Dados.xlsx')
df = df[df['Data'].dt.year.isin([2024, 2025])].copy()

df['Idade_Num'] = pd.to_numeric(df['Idade da Vítima'], errors='coerce')
df['Ano']       = df['Data'].dt.year
df['Mes']       = df['Data'].dt.month
df['Hora_Num']  = pd.to_numeric(df['Hora'].str[:2], errors='coerce')

frequencias.gerar(df)
cruzadas.gerar(df)
graficos_setor.gerar(df)
graficos_barra.gerar(df)
graficos_linha.gerar(df)
posicao.gerar(df)
dispersao.gerar(df)
boxplot.gerar(df)

print("Todos outputs gerados com sucesso!")