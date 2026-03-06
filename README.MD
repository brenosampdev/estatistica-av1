# Análise Descritiva – CVLI Ceará

Trabalho acadêmico da disciplina **Métodos Quantitativos em Computação** (UNIFOR) com análise estatística descritiva dos Crimes Violentos Letais Intencionais (CVLI) no estado do Ceará, com recorte temporal de **2024 a 2025**.

---

## Estrutura do Projeto

```
trabalho-av1/
├── Dados.xlsx               # Base de dados CVLI (SSPDS-CE)
├── main.py                  # Ponto de entrada — executa toda a análise
├── config.py                # Constantes: cores, fonte, pastas de saída
├── README.md
└── analise/
    ├── __init__.py
    ├── utils.py             # Funções reutilizáveis (salvar tabela PNG)
    ├── frequencias.py       # Tabelas de frequência simples e relativa
    ├── cruzadas.py          # Tabelas cruzadas
    ├── graficos_setor.py    # Gráficos de pizza
    ├── graficos_barra.py    # Gráficos de barra
    ├── graficos_linha.py    # Gráficos de linha
    ├── posicao.py           # Medidas de posição e separatrizes
    ├── dispersao.py         # Medidas de dispersão
    └── boxplot.py           # Boxplot
```

---

## Saídas Geradas

Ao executar o projeto, a pasta `output/` é criada automaticamente com a seguinte estrutura:

```
output/
├── tabelas_frequencia/      # 6 PNGs — Natureza, Meio Empregado, Gênero,
│                            #          Escolaridade, Raça, Dia da Semana
├── tabelas_cruzadas/        # 4 PNGs — Meio×Gênero e Escolaridade×Raça
│                            #          (absolutas e relativas)
├── graficos_setor/          # 2 PNGs — Gênero, Meio Empregado
├── graficos_barra/          # 2 PNGs — Dia da Semana, Escolaridade
├── graficos_linha/          # 3 PNGs — Por mês, por ano, por hora (Desenvolvimento)
├── medidas_posicao/         # 1 PNG  — Média, mediana, moda, quartis, percentis (Desenvolvimento)
├── medidas_dispersao/       # 1 PNG  — Variância, desvio padrão, IQR, CV (Desenvolvimento)
└── boxplot/                 # 1 PNG  — Boxplot da idade da vítima (Desenvolvimento)
```

**Total: 18 arquivos PNG.**

---

## Pré-requisitos

Python 3.10 ou superior com as seguintes bibliotecas:

```bash
pip install pandas matplotlib openpyxl
```

---

## Como Executar

1. Coloque o arquivo `Dados.xlsx` na raiz do projeto (mesma pasta que o `main.py`)
2. Instala as dependências
3. Executa:

```bash
python main.py
```

---

## Fonte dos Dados

Secretaria da Segurança Pública e Defesa Social do Ceará (SSPDS-CE)  
Disponível em: https://www.sspds.ce.gov.br/indicadores-de-seguranca-publica/

---

## Autores

Trabalho desenvolvido em dupla por:

- **Breno Sampaio**
- **Lara Cruz**

---

## Disciplina

**Métodos Quantitativos em Computação**  
Centro de Ciências Tecnológicas – UNIFOR  
Fortaleza, 2026