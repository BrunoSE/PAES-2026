#!/usr/bin/env python3
"""
Generate histogram comparing PAES 2026 scores between private and other schools.
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the PAES 2026 data
print("Loading PAES 2026 data...")
df = pd.read_csv(
    'docs/data/Rinden_Admisión2026/ArchivoC_Adm2026REG.csv',
    sep=';',
    decimal=',',
    low_memory=False
)

print(f"Loaded {len(df)} records")

# Filter for graduated students with valid scores
df_filtered = df[
    (df['SITUACION_EGRESO'] == 1) &
    (df['CLEC_REG_ACTUAL'] > 0) &
    (df['MATE1_REG_ACTUAL'] > 0) &
    (df['GRUPO_DEPENDENCIA'].notna())
].copy()

print(f"Filtered to {len(df_filtered)} students with valid scores")

# Calculate PROMEDIO (average of reading comprehension and math)
df_filtered['PROMEDIO'] = (df_filtered['CLEC_REG_ACTUAL'] + df_filtered['MATE1_REG_ACTUAL']) / 2

# Classify schools as Private or Other
df_filtered['tipoEscuela'] = df_filtered['GRUPO_DEPENDENCIA'].apply(
    lambda x: 'Privado' if x == 1 else 'Otro'
)

# Separate the two groups
privado = df_filtered[df_filtered['tipoEscuela'] == 'Privado']['PROMEDIO']
otro = df_filtered[df_filtered['tipoEscuela'] == 'Otro']['PROMEDIO']

print(f"\nPrivate schools: {len(privado)} students ({len(privado)/len(df_filtered)*100:.1f}%)")
print(f"Other schools: {len(otro)} students ({len(otro)/len(df_filtered)*100:.1f}%)")

# Calculate statistics
print(f"\nPrivate schools - Mean: {privado.mean():.1f}, Median: {privado.median():.1f}, Std: {privado.std():.1f}")
print(f"Other schools - Mean: {otro.mean():.1f}, Median: {otro.median():.1f}, Std: {otro.std():.1f}")

# Create the histogram
print("\nGenerating histogram...")
fig, ax = plt.subplots(figsize=(14, 8))

# Define bins
bins = np.linspace(150, 850, 36)

# Plot histograms with percentages (density=True, weights to convert to percentage)
n_privado, bins_privado, patches_privado = ax.hist(
    privado,
    bins=bins,
    alpha=0.6,
    label='Privado (Particulares Pagados)',
    color='steelblue',
    weights=np.ones(len(privado)) / len(privado) * 100,
    edgecolor='white',
    linewidth=0.5
)

n_otro, bins_otro, patches_otro = ax.hist(
    otro,
    bins=bins,
    alpha=0.6,
    label='Otro (Subvencionados, Municipales, Servicios Locales)',
    color='darkorange',
    weights=np.ones(len(otro)) / len(otro) * 100,
    edgecolor='white',
    linewidth=0.5
)

# Customize the plot
ax.set_xlabel('Puntaje promedio PAES 2026', fontsize=12, fontweight='bold')
ax.set_ylabel('Porcentaje de estudiantes (%)', fontsize=12, fontweight='bold')
ax.set_title(
    'Distribución de Puntajes PAES 2026 por Tipo de Establecimiento\n'
    'Comparación porcentual entre Colegios Privados y Otros Establecimientos',
    fontsize=14,
    fontweight='bold',
    pad=20
)

ax.legend(loc='upper right', fontsize=11, framealpha=0.95)
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
ax.set_xlim(150, 850)

# Add source citation
fig.text(
    0.5, 0.02,
    'Fuente: Datos abiertos DEMRE, https://demre.cl/portales/condiciones-uso-informacion-datos-abiertos',
    ha='center',
    fontsize=9,
    style='italic',
    color='gray'
)

# Add statistics box
stats_text = (
    f'Privado: n={len(privado):,} ({len(privado)/len(df_filtered)*100:.1f}%) | '
    f'Media={privado.mean():.1f} | Mediana={privado.median():.1f}\n'
    f'Otro: n={len(otro):,} ({len(otro)/len(df_filtered)*100:.1f}%) | '
    f'Media={otro.mean():.1f} | Mediana={otro.median():.1f}'
)
fig.text(
    0.5, 0.95,
    stats_text,
    ha='center',
    fontsize=10,
    bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3)
)

plt.tight_layout(rect=[0, 0.03, 1, 0.93])

# Save the figure
output_path = 'docs/histogram-private-vs-other.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"\nHistogram saved to: {output_path}")

# Also save a web-optimized version
output_path_web = 'docs/histogram-private-vs-other-web.png'
plt.savefig(output_path_web, dpi=150, bbox_inches='tight')
print(f"Web-optimized version saved to: {output_path_web}")

plt.close()

print("\nDone!")
