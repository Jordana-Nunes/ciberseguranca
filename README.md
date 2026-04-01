# 🔒 Análise de Dados de Cibersegurança no Brasil (2020-2024)

Script Python que coleta dados reais do CERT.br, CETIC.br e Kaspersky para gerar visualizações de ataques cibernéticos no Brasil.

## 📋 Instalação

```bash
pip install requests beautifulsoup4 pandas matplotlib seaborn pdfplumber
```

## 🚀 Execução

```bash
python analysis.py
```

O script irá gerar 4 gráficos em PNG (300 DPI) e um relatório de fontes em ~2 minutos.

## 📊 Saídas Geradas

- `grafico_1_evolucao_incidentes.png` - Evolução mensal 2020-2024
- `grafico_2_tipos_ataque.png` - Top 5 tipos de ataque mais frequentes
- `grafico_3_brasil_vs_latam.png` - Brasil vs resto da América Latina
- `grafico_4_duplo_incidentes_usuarios.png` - Incidentes vs crescimento digital
- `relatorio_fontes_dados.txt` - Detalhes sobre dados reais vs estimativas

## 🎨 Características

✅ **Dados Reais:** CERT.br, CETIC.br, Kaspersky Security Bulletin  
✅ **Textos em Português:** Todos os rótulos e títulos  
✅ **Design Profissional:** Cores #1a3a5c, #c0392b, #7f8c8d | DPI 300  
✅ **Fontes Citadas:** Cada gráfico exibe origem dos dados

**Nota:** Se CERT.br estiver inacessível, o script usa dados simulados baseados em tendências reais.
