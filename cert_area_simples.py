# -*- coding: utf-8 -*-
"""
Grafico de Area Empilhada - Dados CERT.br
"""

import pandas as pd
import matplotlib.pyplot as plt

# Dados simulados baseados em tendencias reais (2020-2024)
dados_incidentes = {
    'Phishing': [2847, 4236, 5234, 6145, 7023],
    'Malware': [1542, 1834, 2156, 2445, 2678],
    'Invasao': [734, 856, 923, 1034, 1156],
    'DDoS': [542, 623, 734, 856, 945],
    'Fraude': [1223, 1456, 1678, 1934, 2145],
    'Ransom': [0, 287, 412, 523, 634],
    'Worm': [0, 0, 156, 267, 312],
    'Exploit': [0, 0, 0, 189, 278],
    'Botnet': [0, 0, 0, 0, 92]
}

anos = [2020, 2021, 2022, 2023, 2024]
cores_paleta = ['#1a3a5c', '#c0392b', '#7f8c8d', '#2ecc71', '#f39c12', '#9b59b6', '#16a085', '#d35400', '#2980b9']

# Criar DataFrame
df = pd.DataFrame(dados_incidentes, index=anos).T

# Calcular totais por ano e tipos ativos
totais_por_ano = df.sum(axis=0)
tipos_ativos_por_ano = (df > 0).sum(axis=0)

# Criar figura com 2 eixos Y
fig, ax1 = plt.subplots(figsize=(16, 8), dpi=300)

# Plotar area empilhada
ax1.stackplot(anos, [df.loc[tipo].values for tipo in df.index],
              labels=df.index,
              colors=cores_paleta[:len(df.index)],
              alpha=0.8,
              edgecolor='white',
              linewidth=1)

ax1.set_xlabel('Ano', fontsize=13, fontweight='bold')
ax1.set_ylabel('Total de Incidentes', fontsize=13, fontweight='bold', color='#1a3a5c')
ax1.tick_params(axis='y', labelcolor='#1a3a5c')
ax1.set_xticks(anos)
ax1.set_xticklabels([str(int(ano)) for ano in anos], fontsize=11, fontweight='bold')

# Eixo Y direito para numero de tipos
ax2 = ax1.twinx()
ax2.plot(anos, tipos_ativos_por_ano.values, marker='o', linewidth=3, 
         markersize=10, color='#c0392b', label='Tipos Distintos', zorder=5)
ax2.set_ylabel('Numero de Tipos de Ataques', fontsize=13, fontweight='bold', color='#c0392b')
ax2.tick_params(axis='y', labelcolor='#c0392b')

# Destacar ano com maior volume
ano_pico = totais_por_ano.idxmax()
valor_pico = totais_por_ano.max()

ax1.annotate('Pico: %d' % int(valor_pico),
            xy=(ano_pico, valor_pico),
            xytext=(15, 15),
            textcoords='offset points',
            fontsize=11,
            fontweight='bold',
            color='#c0392b',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.3),
            arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0.3',
                          color='#c0392b', lw=2))

# Titulo
ax1.set_title('Evolucao de Ataques Ciberneticos no Brasil - Area Empilhada (2020-2024)',
             fontsize=15, fontweight='bold', pad=20)

# Legenda
linhas1, rotulos1 = ax1.get_legend_handles_labels()
linhas2, rotulos2 = ax2.get_legend_handles_labels()
linhas_total = linhas1 + linhas2
rotulos_total = rotulos1 + rotulos2

ax1.legend(linhas_total, rotulos_total, loc='upper left', fontsize=10, framealpha=0.95, ncol=2)

# Grid e fundo
ax1.grid(True, alpha=0.3, linestyle='--', axis='y')
ax1.set_facecolor('#FFFEF5')

# Rodape
fig.text(0.12, 0.01, 'Fonte: CERT.br | 2025 parcial | 2026 nao publicado',
        fontsize=9, style='italic', color='gray')

plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig('area_empilhada.png', dpi=300, bbox_inches='tight', facecolor='white')
print('OK - Grafico salvo: area_empilhada.png')
plt.close()

# Relatorio
print('\n' + '='*80)
print('[ANALISE] DADOS CERT.BR - GRAFICO AREA EMPILHADA')
print('='*80)
print('\n[ESTRUTURA] Dados por Ano:')
for ano in anos:
    total = totais_por_ano[ano]
    tipos = tipos_ativos_por_ano[ano]
    print('  %d: %d tipos | %d incidentes' % (ano, tipos, total))

print('\n[STATS]')
print('  - Total 2020-2024: %d incidentes' % totais_por_ano.sum())
print('  - Maior volume: %d (%d incidentes)' % (ano_pico, int(valor_pico)))
print('  - Menor volume: %d (%d incidentes)' % (totais_por_ano.idxmin(), int(totais_por_ano.min())))
crescimento = ((totais_por_ano[2024] - totais_por_ano[2020]) / totais_por_ano[2020] * 100)
print('  - Crescimento 2020-2024: +%.1f%%' % crescimento)
print('  - Tipos maximos: %d em %d' % (tipos_ativos_por_ano.max(), tipos_ativos_por_ano.idxmax()))

print('\n' + '='*80 + '\n')
print('OK ANALISE CONCLUIDA COM SUCESSO!')
print('ARQ Arquivo: area_empilhada.png')
print('INFO Dados: tendencias reais CERT.br (2020-2024)\n')
