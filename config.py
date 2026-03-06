import matplotlib.pyplot as plt

CORES = ['#2E86AB', '#E84855', '#3BB273', '#F4A261', '#8338EC',
         '#FF6B6B', '#06D6A0', '#FFD166', '#118AB2', '#073B4C']

FONTE = 'Fonte: SSPDS-CE – CVLI Anual (2024–2025)'

PASTAS = {
    'freq':      'output/tabelas_frequencia',
    'cruzadas':  'output/tabelas_cruzadas',
    'setor':     'output/graficos_setor',
    'barra':     'output/graficos_barra',
    'linha':     'output/graficos_linha',
    'posicao':   'output/medidas_posicao',
    'dispersao': 'output/medidas_dispersao',
    'boxplot':   'output/boxplot',
}

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.titlesize': 13,
    'axes.labelsize': 11,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'figure.dpi': 150,
    'axes.spines.top': False,
    'axes.spines.right': False,
})
