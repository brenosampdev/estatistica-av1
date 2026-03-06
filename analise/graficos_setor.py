import matplotlib.pyplot as plt
from config import CORES, FONTE
from .utils import p, salvar_tabela_png


def _pizza(serie, titulo, arquivo):
    contagem = serie.value_counts()
    fig, ax  = plt.subplots(figsize=(7, 7))
    _, texts, autotexts = ax.pie(
        contagem,
        labels=contagem.index,
        autopct='%1.1f%%',
        colors=CORES[:len(contagem)],
        startangle=140,
        pctdistance=0.82,
        wedgeprops=dict(edgecolor='white', linewidth=1.5)
    )
    for t in autotexts:
        t.set_fontsize(9)
    ax.set_title(titulo, fontsize=13, fontweight='bold', pad=20)
    fig.text(0.5, 0.01, FONTE, ha='center', fontsize=8, color='gray')
    plt.tight_layout()
    plt.savefig(p('setor', arquivo), bbox_inches='tight')
    plt.close()
    print(f'[OK] {p("setor", arquivo)}')


def gerar(df):
    _pizza(df['Gênero'],         'Gráfico 1 – Distribuição por Gênero',         'graf_pizza_genero.png')
    _pizza(df['Meio Empregado'], 'Gráfico 2 – Distribuição por Meio Empregado', 'graf_pizza_meio.png')