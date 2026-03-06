import pandas as pd
from .utils import p, salvar_tabela_png

CONFIG = [
    ('Natureza',               'Tabela 1 – Frequência: Natureza',              'tab_freq_natureza.png'),
    ('Meio Empregado',         'Tabela 2 – Frequência: Meio Empregado',         'tab_freq_meio_empregado.png'),
    ('Gênero',                 'Tabela 3 – Frequência: Gênero',                 'tab_freq_genero.png'),
    ('Escolaridade da Vítima', 'Tabela 4 – Frequência: Escolaridade da Vítima', 'tab_freq_escolaridade.png'),
    ('Raça da Vítima',         'Tabela 5 – Frequência: Raça da Vítima',         'tab_freq_raca.png'),
    ('Dia da Semana',          'Tabela 6 – Frequência: Dia da Semana',          'tab_freq_dia_semana.png'),
]


def gerar(df):
    for variavel, titulo, arquivo in CONFIG:
        serie = df[variavel][~df[variavel].str.strip().str.lower().eq('não informada')]
        freq  = serie.value_counts()
        rel   = (freq / freq.sum() * 100).round(2)
        tabela = pd.DataFrame({
            'Categoria':          freq.index,
            'Freq. Simples':      freq.values,
            'Freq. Relativa (%)': [f'{v:.2f}%' for v in rel.values],
        })
        salvar_tabela_png(tabela, titulo, p('freq', arquivo))