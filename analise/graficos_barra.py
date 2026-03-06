import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from config import CORES, FONTE
from .utils import p, salvar_tabela_png


def gerar(df):
    # ── Dia da Semana ──────────────────────────────────────────────────────────
    ordem_dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
    df_dias = df['Dia da Semana'].value_counts().reindex(ordem_dias)

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(df_dias.index, df_dias.values, color=CORES[:7], edgecolor='white')
    ax.bar_label(bars, fmt='%d', padding=3, fontsize=9)
    ax.set_title('Gráfico 3 – Ocorrências por Dia da Semana', fontweight='bold')
    ax.set_ylabel('Frequência')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
    fig.text(0.5, -0.02, FONTE, ha='center', fontsize=8, color='gray')
    plt.tight_layout()
    plt.savefig(p('barra', 'graf_barra_diasemana.png'), bbox_inches='tight')
    plt.close()
    print(f'[OK] {p("barra", "graf_barra_diasemana.png")}')

    # ── Escolaridade da Vítima ─────────────────────────────────────────────────
    ordem_esc = [
        'Não Alfabetizado', 'Alfabetizado',
        'Ensino Fundamental Incompleto', 'Ensino Fundamental Completo',
        'Ensino Médio Incompleto', 'Ensino Médio Completo',
        'Superior Incompleto', 'Superior Completo',
    ]
    df_esc = (
        df[df['Escolaridade da Vítima'].str.strip().str.lower() != 'não informada']
        ['Escolaridade da Vítima']
        .value_counts()
        .reindex(ordem_esc)
        .dropna()
    )

    fig, ax = plt.subplots(figsize=(12, 5))
    bars = ax.bar(df_esc.index, df_esc.values, color=CORES[:len(df_esc)], edgecolor='white')
    ax.bar_label(bars, fmt='%d', padding=3, fontsize=9)
    ax.set_title('Gráfico 4 – Ocorrências por Escolaridade da Vítima', fontweight='bold')
    ax.set_ylabel('Frequência')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x):,}'))
    plt.xticks(rotation=35, ha='right')
    fig.text(0.5, -0.02, FONTE, ha='center', fontsize=8, color='gray')
    plt.tight_layout()
    plt.savefig(p('barra', 'graf_barra_escolaridade.png'), bbox_inches='tight')
    plt.close()
    print(f'[OK] {p("barra", "graf_barra_escolaridade.png")}')
