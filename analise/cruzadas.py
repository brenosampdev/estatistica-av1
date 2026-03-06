import pandas as pd
from .utils import p, salvar_tabela_png


def _gerar_cruzada(df_data, var1, var2, titulo_abs, titulo_rel, arquivo_abs, arquivo_rel):
    # Frequências absolutas
    ct = pd.crosstab(df_data[var1], df_data[var2], margins=True, margins_name='Total')
    ct_reset = ct.reset_index()
    ct_reset.columns = [str(c) for c in ct_reset.columns]
    salvar_tabela_png(ct_reset, titulo_abs, p('cruzadas', arquivo_abs))

    # Frequências relativas (% por linha)
    ct_pct = pd.crosstab(df_data[var1], df_data[var2], normalize='index').mul(100).round(2)
    ct_pct = ct_pct.map(lambda x: f'{x:.2f}%')
    ct_pct_reset = ct_pct.reset_index()
    ct_pct_reset.columns = [str(c) for c in ct_pct_reset.columns]
    salvar_tabela_png(ct_pct_reset, titulo_rel, p('cruzadas', arquivo_rel))


def gerar(df):
    # Meio Empregado × Gênero
    _gerar_cruzada(
        df, 'Meio Empregado', 'Gênero',
        'Tabela 7 – Cruzada: Meio Empregado × Gênero (Absolutas)',
        'Tabela 8 – Cruzada: Meio Empregado × Gênero (Relativas %)',
        'tab_cruzada_meio_genero_abs.png',
        'tab_cruzada_meio_genero_rel.png',
    )

    # Escolaridade × Raça (sem "Não Informada" em ambas as variáveis)
    df_filtrado = df[
        (~df['Escolaridade da Vítima'].str.strip().str.lower().eq('não informada')) &
        (~df['Raça da Vítima'].str.strip().str.lower().eq('não informada'))
    ]
    _gerar_cruzada(
        df_filtrado, 'Escolaridade da Vítima', 'Raça da Vítima',
        'Tabela 9 – Cruzada: Escolaridade × Raça (Absolutas)',
        'Tabela 10 – Cruzada: Escolaridade × Raça (Relativas %)',
        'tab_cruzada_escolaridade_raca_abs.png',
        'tab_cruzada_escolaridade_raca_rel.png',
    )