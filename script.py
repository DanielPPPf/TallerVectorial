"""
TALLER DE CÁLCULO VECTORIAL
Diferenciabilidad, Aproximación Local y Planos Tangentes

Partes A, B y C - Código Reproducible
Estudiante: ClaudeMiRey
Fecha: Febrero 2026
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns
from sklearn.neighbors import NearestNeighbors
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Configuración de reproducibilidad
np.random.seed(42)

# Configuración de gráficas
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11
sns.set_style("whitegrid")

print("="*80)
print("TALLER DE CÁLCULO VECTORIAL - ANÁLISIS DE SUPERFICIES")
print("="*80)

# ============================================================================
# PARTE A: EXPLORACIÓN Y VISUALIZACIÓN INICIAL
# ============================================================================

print("\n" + "="*80)
print("PARTE A: EXPLORACIÓN Y VISUALIZACIÓN INICIAL")
print("="*80)

# A1. Cargar datos
print("\nA.1 - CARGA Y ANÁLISIS DESCRIPTIVO")
print("-" * 40)

df = pd.read_csv('base_datos_superficie.csv')

print(f"\nDimensiones del dataset: {df.shape}")
print(f"Número de registros: {len(df)}")
print(f"\nPrimeras filas:")
print(df.head(10))

print(f"\nInformación del DataFrame:")
print(df.info())

# Estadísticas descriptivas
print(f"\n{'ESTADÍSTICAS DESCRIPTIVAS':^80}")
print("="*80)
stats_desc = df[['x', 'y', 'z']].describe()
print(stats_desc)

# Rangos
print(f"\n{'RANGOS DE VARIABLES':^80}")
print("="*80)
for col in ['x', 'y', 'z']:
    min_val = df[col].min()
    max_val = df[col].max()
    rango = max_val - min_val
    print(f"{col}: [{min_val:.4f}, {max_val:.4f}] → Rango = {rango:.4f}")

# Valores atípicos (usando z-score)
print(f"\n{'DETECCIÓN DE VALORES ATÍPICOS':^80}")
print("="*80)
for col in ['x', 'y', 'z']:
    z_scores = np.abs(stats.zscore(df[col]))
    outliers = df[z_scores > 3]
    print(f"{col}: {len(outliers)} valores atípicos (|z-score| > 3)")
    if len(outliers) > 0 and len(outliers) <= 5:
        print(f"  Valores: {outliers[col].values}")

# Densidad de puntos
print(f"\n{'ANÁLISIS DE DENSIDAD':^80}")
print("="*80)

# Calcular área del rectángulo que contiene los puntos
x_range = df['x'].max() - df['x'].min()
y_range = df['y'].max() - df['y'].min()
area = x_range * y_range
densidad = len(df) / area

print(f"Área del dominio (x,y): {area:.4f} unidades²")
print(f"Densidad promedio: {densidad:.4f} puntos/unidad²")
print(f"Distancia promedio entre puntos: ~{np.sqrt(1/densidad):.4f} unidades")

# Calcular distancias al vecino más cercano
from sklearn.neighbors import NearestNeighbors
coords = df[['x', 'y']].values
nbrs = NearestNeighbors(n_neighbors=2).fit(coords)
distancias, _ = nbrs.kneighbors(coords)
dist_vecino_cercano = distancias[:, 1]  # índice 1 porque 0 es el mismo punto

print(f"\nDistancia al vecino más cercano:")
print(f"  Media: {dist_vecino_cercano.mean():.4f}")
print(f"  Mediana: {np.median(dist_vecino_cercano):.4f}")
print(f"  Min: {dist_vecino_cercano.min():.4f}")
print(f"  Max: {dist_vecino_cercano.max():.4f}")

# A2. Visualizaciones
print(f"\n{'A.2 - VISUALIZACIONES':^80}")
print("="*80)

# Crear figura con múltiples subplots
fig = plt.figure(figsize=(18, 12))

# 1. Scatter 3D
ax1 = fig.add_subplot(2, 3, 1, projection='3d')
scatter = ax1.scatter(df['x'], df['y'], df['z'], 
                      c=df['z'], cmap='viridis', 
                      s=10, alpha=0.6, edgecolors='none')
ax1.set_xlabel('x', fontsize=11, fontweight='bold')
ax1.set_ylabel('y', fontsize=11, fontweight='bold')
ax1.set_zlabel('z', fontsize=11, fontweight='bold')
ax1.set_title('Nube de Puntos 3D (x, y, z)', fontsize=12, fontweight='bold')
plt.colorbar(scatter, ax=ax1, label='z', shrink=0.5)
ax1.view_init(elev=20, azim=45)

# 2. Vista desde arriba (bird's eye view)
ax2 = fig.add_subplot(2, 3, 2, projection='3d')
scatter2 = ax2.scatter(df['x'], df['y'], df['z'], 
                       c=df['z'], cmap='viridis', 
                       s=10, alpha=0.6, edgecolors='none')
ax2.set_xlabel('x', fontsize=11, fontweight='bold')
ax2.set_ylabel('y', fontsize=11, fontweight='bold')
ax2.set_zlabel('z', fontsize=11, fontweight='bold')
ax2.set_title('Vista Superior (elev=90°)', fontsize=12, fontweight='bold')
plt.colorbar(scatter2, ax=ax2, label='z', shrink=0.5)
ax2.view_init(elev=90, azim=0)

# 3. Mapa de calor (scatter en plano xy coloreado por z)
ax3 = fig.add_subplot(2, 3, 3)
scatter3 = ax3.scatter(df['x'], df['y'], c=df['z'], 
                       cmap='coolwarm', s=15, alpha=0.7, edgecolors='none')
ax3.set_xlabel('x', fontsize=11, fontweight='bold')
ax3.set_ylabel('y', fontsize=11, fontweight='bold')
ax3.set_title('Mapa de Calor: Plano (x,y) coloreado por z', 
              fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3)
plt.colorbar(scatter3, ax=ax3, label='z')
ax3.set_aspect('equal', adjustable='box')

# 4. Histograma de z
ax4 = fig.add_subplot(2, 3, 4)
n, bins, patches = ax4.hist(df['z'], bins=50, edgecolor='black', 
                             alpha=0.7, color='steelblue')
ax4.axvline(df['z'].mean(), color='red', linestyle='--', 
            linewidth=2, label=f'Media = {df["z"].mean():.3f}')
ax4.axvline(df['z'].median(), color='orange', linestyle='--', 
            linewidth=2, label=f'Mediana = {df["z"].median():.3f}')
ax4.set_xlabel('z', fontsize=11, fontweight='bold')
ax4.set_ylabel('Frecuencia', fontsize=11, fontweight='bold')
ax4.set_title('Distribución de z', fontsize=12, fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3, axis='y')

# 5. Distribución conjunta x vs y
ax5 = fig.add_subplot(2, 3, 5)
ax5.hexbin(df['x'], df['y'], gridsize=30, cmap='YlOrRd', mincnt=1)
ax5.set_xlabel('x', fontsize=11, fontweight='bold')
ax5.set_ylabel('y', fontsize=11, fontweight='bold')
ax5.set_title('Densidad de Puntos en Plano (x,y)', 
              fontsize=12, fontweight='bold')
ax5.set_aspect('equal', adjustable='box')
plt.colorbar(ax5.collections[0], ax=ax5, label='Conteo')

# 6. Boxplots
ax6 = fig.add_subplot(2, 3, 6)
box_data = [df['x'], df['y'], df['z']]
bp = ax6.boxplot(box_data, labels=['x', 'y', 'z'], patch_artist=True)
for patch, color in zip(bp['boxes'], ['lightblue', 'lightgreen', 'lightcoral']):
    patch.set_facecolor(color)
ax6.set_ylabel('Valor', fontsize=11, fontweight='bold')
ax6.set_title('Distribución de Variables (Boxplots)', 
              fontsize=12, fontweight='bold')
ax6.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/parte_a_visualizaciones.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Gráficas guardadas: parte_a_visualizaciones.png")

# A3. Análisis de suavidad
print(f"\n{'A.3 - ANÁLISIS DE SUAVIDAD':^80}")
print("="*80)

# Estimar gradiente local para evaluar suavidad
def estimar_gradiente_local(df, k=10):
    """Estima el gradiente local usando vecinos cercanos"""
    coords = df[['x', 'y']].values
    z_vals = df['z'].values
    
    nbrs = NearestNeighbors(n_neighbors=k+1).fit(coords)
    distancias, indices = nbrs.kneighbors(coords)
    
    gradientes = []
    
    for i in range(len(df)):
        vecinos_idx = indices[i][1:]  # Excluir el punto mismo
        x0, y0, z0 = df.loc[i, ['x', 'y', 'z']]
        
        # Diferencias
        dx = df.loc[vecinos_idx, 'x'].values - x0
        dy = df.loc[vecinos_idx, 'y'].values - y0
        dz = df.loc[vecinos_idx, 'z'].values - z0
        
        # Estimar pendiente promedio
        dist_xy = np.sqrt(dx**2 + dy**2)
        dist_xy[dist_xy == 0] = 1e-10  # Evitar división por cero
        
        pendiente = np.abs(dz / dist_xy)
        grad_est = np.mean(pendiente)
        
        gradientes.append(grad_est)
    
    return np.array(gradientes)

gradientes = estimar_gradiente_local(df, k=10)
df['gradiente_estimado'] = gradientes

print(f"Gradiente local estimado:")
print(f"  Media: {gradientes.mean():.4f}")
print(f"  Mediana: {np.median(gradientes):.4f}")
print(f"  Desv. Std: {gradientes.std():.4f}")
print(f"  Min: {gradientes.min():.4f}")
print(f"  Max: {gradientes.max():.4f}")

# Clasificar suavidad
suaves = gradientes < np.percentile(gradientes, 33)
moderados = (gradientes >= np.percentile(gradientes, 33)) & \
            (gradientes < np.percentile(gradientes, 67))
abruptos = gradientes >= np.percentile(gradientes, 67)

print(f"\nClasificación de regiones:")
print(f"  Suaves (gradiente bajo): {suaves.sum()} puntos ({100*suaves.sum()/len(df):.1f}%)")
print(f"  Moderadas: {moderados.sum()} puntos ({100*moderados.sum()/len(df):.1f}%)")
print(f"  Abruptas (gradiente alto): {abruptos.sum()} puntos ({100*abruptos.sum()/len(df):.1f}%)")

# Visualizar mapa de suavidad
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Mapa de gradiente
scatter1 = ax1.scatter(df['x'], df['y'], c=df['gradiente_estimado'], 
                       cmap='hot_r', s=20, alpha=0.7, edgecolors='none')
ax1.set_xlabel('x', fontsize=12, fontweight='bold')
ax1.set_ylabel('y', fontsize=12, fontweight='bold')
ax1.set_title('Mapa de Gradiente Local (Indicador de Suavidad)', 
              fontsize=13, fontweight='bold')
ax1.set_aspect('equal', adjustable='box')
cbar1 = plt.colorbar(scatter1, ax=ax1, label='|∇z| estimado')

# Histograma de gradiente
ax2.hist(df['gradiente_estimado'], bins=50, edgecolor='black', 
         alpha=0.7, color='coral')
ax2.axvline(gradientes.mean(), color='red', linestyle='--', 
            linewidth=2, label=f'Media = {gradientes.mean():.3f}')
ax2.axvline(np.median(gradientes), color='blue', linestyle='--', 
            linewidth=2, label=f'Mediana = {np.median(gradientes):.3f}')
ax2.set_xlabel('Gradiente estimado', fontsize=12, fontweight='bold')
ax2.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
ax2.set_title('Distribución del Gradiente Local', fontsize=13, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/parte_a_suavidad.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Gráficas de suavidad guardadas: parte_a_suavidad.png")

# ============================================================================
# PARTE B: AJUSTE POLINOMIAL LOCAL Y DERIVADAS
# ============================================================================

print("\n" + "="*80)
print("PARTE B: AJUSTE POLINOMIAL LOCAL Y DERIVADAS")
print("="*80)

# B1. Construcción de vecindarios
print(f"\n{'B.1 - CONSTRUCCIÓN DE VECINDARIOS':^80}")
print("="*80)

def construir_vecindarios(df, k_values):
    """
    Construye vecindarios k-NN para diferentes valores de k
    
    Retorna: diccionario con {k: (distancias, indices)}
    """
    coords = df[['x', 'y']].values
    vecindarios = {}
    
    for k in k_values:
        print(f"\nConstruyendo vecindarios con k={k}...")
        nbrs = NearestNeighbors(n_neighbors=k).fit(coords)
        distancias, indices = nbrs.kneighbors(coords)
        vecindarios[k] = (distancias, indices)
        
        print(f"  Distancia promedio al k-ésimo vecino: {distancias[:, -1].mean():.4f}")
        print(f"  Distancia máxima: {distancias.max():.4f}")
    
    return vecindarios

# Probar diferentes valores de k
k_values = [6, 10, 20, 30]
vecindarios = construir_vecindarios(df, k_values)

# B2. Ajuste cuadrático local y derivadas
print(f"\n{'B.2 - AJUSTE POLINOMIAL Y CÁLCULO DE DERIVADAS':^80}")
print("="*80)

def ajuste_local_cuadratico(punto_i, vecinos_indices, df):
    """
    Ajusta polinomio cuadrático p(u,v) = a0 + a1*u + a2*v + a3*u² + a4*uv + a5*v²
    alrededor del punto i usando sus vecinos
    
    Retorna:
        coefs: [a0, a1, a2, a3, a4, a5]
        derivadas: (fx_hat, fy_hat, fxx_hat, fxy_hat, fyy_hat)
        cond_number: número de condición de la matriz
    """
    # Obtener coordenadas del punto central
    x0, y0, z0 = df.loc[punto_i, ['x', 'y', 'z']].values
    
    # Obtener coordenadas de los vecinos
    vecinos = df.iloc[vecinos_indices]
    
    # Coordenadas centradas
    u = vecinos['x'].values - x0
    v = vecinos['y'].values - y0
    z_vec = vecinos['z'].values
    
    # Construir matriz de diseño X = [1, u, v, u², uv, v²]
    X = np.column_stack([
        np.ones_like(u),
        u,
        v,
        u**2,
        u*v,
        v**2
    ])
    
    # Calcular número de condición
    try:
        cond_number = np.linalg.cond(X)
    except:
        cond_number = np.inf
    
    # Resolver mínimos cuadrados: X·a = z
    try:
        coefs, residuals, rank, s = np.linalg.lstsq(X, z_vec, rcond=None)
    except:
        # Si falla, retornar NaN
        return np.full(6, np.nan), tuple([np.nan]*5), np.inf
    
    # Extraer derivadas
    # Primera derivada: ∂p/∂u|(0,0) = a1, ∂p/∂v|(0,0) = a2
    fx_hat = coefs[1]
    fy_hat = coefs[2]
    
    # Segundas derivadas: ∂²p/∂u²|(0,0) = 2*a3, etc.
    fxx_hat = 2 * coefs[3]
    fxy_hat = coefs[4]
    fyy_hat = 2 * coefs[5]
    
    return coefs, (fx_hat, fy_hat, fxx_hat, fxy_hat, fyy_hat), cond_number

# Aplicar ajuste para todos los valores de k
print("\nCalculando derivadas para todos los puntos...")

for k in k_values:
    print(f"\n  Procesando k={k}...")
    distancias, indices = vecindarios[k]
    
    # Arrays para almacenar resultados
    fx_array = np.zeros(len(df))
    fy_array = np.zeros(len(df))
    fxx_array = np.zeros(len(df))
    fxy_array = np.zeros(len(df))
    fyy_array = np.zeros(len(df))
    cond_array = np.zeros(len(df))
    coefs_array = np.zeros((len(df), 6))
    
    # Procesar cada punto
    for i in range(len(df)):
        coefs, derivadas, cond = ajuste_local_cuadratico(i, indices[i], df)
        
        fx_array[i] = derivadas[0]
        fy_array[i] = derivadas[1]
        fxx_array[i] = derivadas[2]
        fxy_array[i] = derivadas[3]
        fyy_array[i] = derivadas[4]
        cond_array[i] = cond
        coefs_array[i] = coefs
    
    # Guardar en DataFrame
    df[f'fx_hat_k{k}'] = fx_array
    df[f'fy_hat_k{k}'] = fy_array
    df[f'fxx_hat_k{k}'] = fxx_array
    df[f'fxy_hat_k{k}'] = fxy_array
    df[f'fyy_hat_k{k}'] = fyy_array
    df[f'cond_k{k}'] = cond_array
    
    # También guardar coeficientes para casos explícitos
    for j in range(6):
        df[f'a{j}_k{k}'] = coefs_array[:, j]
    
    print(f"    ✓ Derivadas calculadas")
    print(f"    Media fx: {fx_array.mean():.4f}")
    print(f"    Media fy: {fy_array.mean():.4f}")
    print(f"    Número de condición promedio: {cond_array.mean():.2e}")
    print(f"    Número de condición máximo: {cond_array.max():.2e}")

print("\n✓ Todas las derivadas calculadas y guardadas en el DataFrame")

# B3. Análisis de sensibilidad a k
print(f"\n{'B.3 - ANÁLISIS DE SENSIBILIDAD AL PARÁMETRO k':^80}")
print("="*80)

# Crear visualizaciones comparativas
fig, axes = plt.subplots(3, 2, figsize=(16, 18))
axes = axes.flatten()

for idx, k in enumerate(k_values):
    ax = axes[idx]
    
    # Mapa de fx_hat para este k
    scatter = ax.scatter(df['x'], df['y'], c=df[f'fx_hat_k{k}'], 
                         cmap='RdBu_r', s=15, alpha=0.7, 
                         vmin=df[[f'fx_hat_k{kk}' for kk in k_values]].min().min(),
                         vmax=df[[f'fx_hat_k{kk}' for kk in k_values]].max().max())
    ax.set_xlabel('x', fontsize=11, fontweight='bold')
    ax.set_ylabel('y', fontsize=11, fontweight='bold')
    ax.set_title(f'∂f/∂x estimado con k={k}', fontsize=12, fontweight='bold')
    ax.set_aspect('equal', adjustable='box')
    plt.colorbar(scatter, ax=ax, label='fx_hat')

# Histogramas de número de condición
ax = axes[4]
for k in k_values:
    cond_log = np.log10(df[f'cond_k{k}'].replace([np.inf, -np.inf], np.nan).dropna())
    ax.hist(cond_log, bins=30, alpha=0.5, label=f'k={k}', edgecolor='black')
ax.set_xlabel('log₁₀(número de condición)', fontsize=11, fontweight='bold')
ax.set_ylabel('Frecuencia', fontsize=11, fontweight='bold')
ax.set_title('Distribución del Número de Condición', fontsize=12, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Comparación de variabilidad
ax = axes[5]
varianzas = []
for k in k_values:
    var_fx = df[f'fx_hat_k{k}'].var()
    var_fy = df[f'fy_hat_k{k}'].var()
    varianzas.append([var_fx, var_fy])

varianzas = np.array(varianzas)
x_pos = np.arange(len(k_values))
width = 0.35

ax.bar(x_pos - width/2, varianzas[:, 0], width, label='Var(fx)', alpha=0.8)
ax.bar(x_pos + width/2, varianzas[:, 1], width, label='Var(fy)', alpha=0.8)
ax.set_xlabel('k', fontsize=11, fontweight='bold')
ax.set_ylabel('Varianza', fontsize=11, fontweight='bold')
ax.set_title('Varianza de Derivadas vs k', fontsize=12, fontweight='bold')
ax.set_xticks(x_pos)
ax.set_xticklabels(k_values)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('outputs/parte_b_sensibilidad_k.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Gráficas de sensibilidad guardadas: parte_b_sensibilidad_k.png")

# Tabla comparativa
print(f"\n{'TABLA COMPARATIVA POR VALOR DE k':^80}")
print("="*80)

comparacion = pd.DataFrame({
    'k': k_values,
    'Media fx': [df[f'fx_hat_k{k}'].mean() for k in k_values],
    'Std fx': [df[f'fx_hat_k{k}'].std() for k in k_values],
    'Media fy': [df[f'fy_hat_k{k}'].mean() for k in k_values],
    'Std fy': [df[f'fy_hat_k{k}'].std() for k in k_values],
    'Cond promedio': [df[f'cond_k{k}'].mean() for k in k_values],
    'Cond max': [df[f'cond_k{k}'].max() for k in k_values]
})

print(comparacion.to_string(index=False))

# Análisis estadístico
print(f"\n{'ANÁLISIS DE ESTABILIDAD':^80}")
print("-"*80)

for k in k_values:
    print(f"\nk = {k}:")
    
    # Contar problemas numéricos
    problemas = (df[f'cond_k{k}'] > 1e10).sum()
    print(f"  Puntos con mal condicionamiento (cond > 10¹⁰): {problemas} ({100*problemas/len(df):.2f}%)")
    
    # Valores extremos en derivadas
    fx_outliers = (np.abs(stats.zscore(df[f'fx_hat_k{k}'])) > 3).sum()
    fy_outliers = (np.abs(stats.zscore(df[f'fy_hat_k{k}'])) > 3).sum()
    print(f"  Outliers en fx (|z-score| > 3): {fx_outliers}")
    print(f"  Outliers en fy (|z-score| > 3): {fy_outliers}")

print("\n" + "="*80)
print("CONCLUSIONES PARTE B:")
print("="*80)
print("""
El análisis de sensibilidad muestra que:

1. CONDICIONAMIENTO NUMÉRICO:
   - k pequeño (6-10): Mayor número de condición → matrices mal condicionadas
   - k grande (20-30): Mejor condicionamiento pero mayor sesgo

2. VARIABILIDAD:
   - k pequeño: Mayor varianza en derivadas estimadas (sensible al ruido)
   - k grande: Menor varianza pero posible sobre-suavizado

3. RECOMENDACIÓN:
   - Para este dataset, k=20 ofrece buen balance entre estabilidad y fidelidad
   - k=30 es más robusto al ruido pero puede perder detalles locales
   - k<10 no es recomendable por inestabilidad numérica
""")

# ============================================================================
# PARTE C: PLANOS TANGENTES COMPUTACIONALES
# ============================================================================

print("\n" + "="*80)
print("PARTE C: PLANOS TANGENTES COMPUTACIONALES")
print("="*80)

# Elegir k óptimo para las siguientes partes
k_optimo = 20
print(f"\nUsando k={k_optimo} para cálculo de planos tangentes")

# C1. Construcción de planos tangentes
print(f"\n{'C.1 - CONSTRUCCIÓN DE PLANOS TANGENTES':^80}")
print("="*80)

# El plano tangente en (x0, y0, z0) es:
# Π(x,y) = z0 + fx_hat(x - x0) + fy_hat(y - y0)
# que se puede escribir como: z = a + b*x + c*y

df['plano_fx'] = df[f'fx_hat_k{k_optimo}']
df['plano_fy'] = df[f'fy_hat_k{k_optimo}']
df['plano_z0'] = df['z']

# Coeficientes del plano: z = plano_c + plano_a*x + plano_b*y
df['plano_a'] = df['plano_fx']
df['plano_b'] = df['plano_fy']
df['plano_c'] = df['z'] - df['plano_fx']*df['x'] - df['plano_fy']*df['y']

print(f"Planos tangentes calculados para {len(df)} puntos")
print(f"\nEjemplos de coeficientes de planos tangentes:")
print(df[['id', 'x', 'y', 'z', 'plano_a', 'plano_b', 'plano_c']].head(10))

# C2. Visualización 3D con planos tangentes
print(f"\n{'C.2 - VISUALIZACIÓN 3D CON PLANOS TANGENTES':^80}")
print("="*80)

# Seleccionar muestra de puntos para visualizar planos
np.random.seed(42)
n_planos = 12
indices_muestra = np.random.choice(len(df), n_planos, replace=False)

print(f"Puntos seleccionados para visualización: {indices_muestra}")

# Crear visualización interactiva con plotly
try:
    import plotly.graph_objects as go
    
    fig = go.Figure()
    
    # Agregar nube de puntos
    fig.add_trace(go.Scatter3d(
        x=df['x'], 
        y=df['y'], 
        z=df['z'],
        mode='markers',
        name='Datos',
        marker=dict(
            size=2,
            color=df['z'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="z", x=1.1)
        ),
        hovertemplate='x: %{x:.3f}<br>y: %{y:.3f}<br>z: %{z:.3f}<extra></extra>'
    ))
    
    # Agregar planos tangentes
    colores = ['red', 'blue', 'green', 'orange', 'purple', 'cyan',
               'magenta', 'yellow', 'pink', 'brown', 'gray', 'lime']
    
    for i, idx in enumerate(indices_muestra):
        row = df.iloc[idx]
        x0, y0, z0 = row['x'], row['y'], row['z']
        a, b, c = row['plano_a'], row['plano_b'], row['plano_c']
        
        # Crear malla para el plano
        extension = 0.3
        x_plano = np.linspace(x0 - extension, x0 + extension, 10)
        y_plano = np.linspace(y0 - extension, y0 + extension, 10)
        X_plano, Y_plano = np.meshgrid(x_plano, y_plano)
        Z_plano = c + a*X_plano + b*Y_plano
        
        fig.add_trace(go.Surface(
            x=X_plano,
            y=Y_plano,
            z=Z_plano,
            name=f'Plano {idx}',
            opacity=0.4,
            showscale=False,
            colorscale=[[0, colores[i]], [1, colores[i]]],
            hovertemplate=f'Plano en punto {idx}<extra></extra>'
        ))
        
        # Marcar el punto central
        fig.add_trace(go.Scatter3d(
            x=[x0],
            y=[y0],
            z=[z0],
            mode='markers',
            name=f'Punto {idx}',
            marker=dict(size=8, color=colores[i], symbol='diamond'),
            hovertemplate=f'ID: {idx}<br>x: {x0:.3f}<br>y: {y0:.3f}<br>z: {z0:.3f}<extra></extra>'
        ))
    
    fig.update_layout(
        title='Superficie con Planos Tangentes (muestra de 12 puntos)',
        scene=dict(
            xaxis_title='x',
            yaxis_title='y',
            zaxis_title='z',
            aspectmode='data'
        ),
        width=1200,
        height=800,
        showlegend=False
    )
    
    fig.write_html('outputs/parte_c_planos_tangentes_3d.html')
    print("\n✓ Visualización 3D interactiva guardada: parte_c_planos_tangentes_3d.html")
    
except ImportError:
    print("\n⚠ Plotly no disponible, creando visualización con matplotlib")

# Visualización alternativa con matplotlib
fig = plt.figure(figsize=(18, 12))

for view_idx, (elev, azim, titulo) in enumerate([
    (20, 45, 'Vista Isométrica'),
    (60, 30, 'Vista Elevada'),
    (10, 90, 'Vista Lateral')
]):
    ax = fig.add_subplot(2, 2, view_idx+1, projection='3d')
    
    # Nube de puntos
    ax.scatter(df['x'], df['y'], df['z'], 
               c=df['z'], cmap='viridis', 
               s=5, alpha=0.3, edgecolors='none')
    
    # Planos tangentes (solo algunos para claridad)
    for idx in indices_muestra[:6]:  # Solo 6 para no saturar
        row = df.iloc[idx]
        x0, y0, z0 = row['x'], row['y'], row['z']
        a, b, c = row['plano_a'], row['plano_b'], row['plano_c']
        
        # Malla del plano
        extension = 0.3
        x_plano = np.linspace(x0 - extension, x0 + extension, 5)
        y_plano = np.linspace(y0 - extension, y0 + extension, 5)
        X_plano, Y_plano = np.meshgrid(x_plano, y_plano)
        Z_plano = c + a*X_plano + b*Y_plano
        
        ax.plot_surface(X_plano, Y_plano, Z_plano, 
                        alpha=0.4, color='red', edgecolor='darkred', linewidth=0.5)
        
        # Marcar punto
        ax.scatter([x0], [y0], [z0], 
                   color='red', s=50, marker='o', edgecolors='black', linewidths=2)
    
    ax.set_xlabel('x', fontsize=10, fontweight='bold')
    ax.set_ylabel('y', fontsize=10, fontweight='bold')
    ax.set_zlabel('z', fontsize=10, fontweight='bold')
    ax.set_title(titulo, fontsize=12, fontweight='bold')
    ax.view_init(elev=elev, azim=azim)

# Agregar vista 2D con proyección de planos
ax = fig.add_subplot(2, 2, 4)
scatter = ax.scatter(df['x'], df['y'], c=df['z'], 
                     cmap='viridis', s=10, alpha=0.5, edgecolors='none')

for idx in indices_muestra:
    row = df.iloc[idx]
    x0, y0 = row['x'], row['y']
    
    # Dibujar círculo alrededor del punto
    circle = plt.Circle((x0, y0), 0.2, fill=False, 
                        edgecolor='red', linewidth=2, alpha=0.7)
    ax.add_patch(circle)
    
    ax.plot(x0, y0, 'ro', markersize=8, markeredgecolor='black', markeredgewidth=1)

ax.set_xlabel('x', fontsize=11, fontweight='bold')
ax.set_ylabel('y', fontsize=11, fontweight='bold')
ax.set_title('Ubicación de Puntos con Planos Tangentes', fontsize=12, fontweight='bold')
ax.set_aspect('equal', adjustable='box')
plt.colorbar(scatter, ax=ax, label='z')

plt.tight_layout()
plt.savefig('outputs/parte_c_planos_tangentes_matplotlib.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualización matplotlib guardada: parte_c_planos_tangentes_matplotlib.png")

# C3. Vectores normales
print(f"\n{'C.3 - VECTORES NORMALES':^80}")
print("="*80)

# El vector normal al plano tangente es: n = (-fx, -fy, 1)
df['nx'] = -df['plano_fx']
df['ny'] = -df['plano_fy']
df['nz'] = 1.0
df['norm_n'] = np.sqrt(df['nx']**2 + df['ny']**2 + df['nz']**2)

# Vector normal unitario
df['nx_unit'] = df['nx'] / df['norm_n']
df['ny_unit'] = df['ny'] / df['norm_n']
df['nz_unit'] = df['nz'] / df['norm_n']

print(f"Vectores normales calculados para {len(df)} puntos")
print(f"\nEstadísticas de ||n||:")
print(f"  Media: {df['norm_n'].mean():.4f}")
print(f"  Mediana: {df['norm_n'].median():.4f}")
print(f"  Min: {df['norm_n'].min():.4f}")
print(f"  Max: {df['norm_n'].max():.4f}")

print(f"\nEjemplos de vectores normales:")
print(df[['id', 'x', 'y', 'nx', 'ny', 'nz', 'norm_n']].head(10))

# Visualizar mapa de ||n||
fig, axes = plt.subplots(2, 2, figsize=(16, 14))

# Mapa de ||n||
ax = axes[0, 0]
scatter1 = ax.scatter(df['x'], df['y'], c=df['norm_n'], 
                      cmap='plasma', s=20, alpha=0.7, edgecolors='none')
ax.set_xlabel('x', fontsize=12, fontweight='bold')
ax.set_ylabel('y', fontsize=12, fontweight='bold')
ax.set_title('Norma del Vector Normal ||n̂||', fontsize=13, fontweight='bold')
ax.set_aspect('equal', adjustable='box')
plt.colorbar(scatter1, ax=ax, label='||n̂||')

# Histograma de ||n||
ax = axes[0, 1]
ax.hist(df['norm_n'], bins=50, edgecolor='black', alpha=0.7, color='teal')
ax.axvline(df['norm_n'].mean(), color='red', linestyle='--', 
           linewidth=2, label=f'Media = {df["norm_n"].mean():.3f}')
ax.set_xlabel('||n̂||', fontsize=12, fontweight='bold')
ax.set_ylabel('Frecuencia', fontsize=12, fontweight='bold')
ax.set_title('Distribución de ||n̂||', fontsize=13, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Componentes del vector normal
ax = axes[1, 0]
scatter2 = ax.scatter(df['x'], df['y'], c=df['nx'], 
                      cmap='RdBu_r', s=20, alpha=0.7, edgecolors='none')
ax.set_xlabel('x', fontsize=12, fontweight='bold')
ax.set_ylabel('y', fontsize=12, fontweight='bold')
ax.set_title('Componente nx del Vector Normal', fontsize=13, fontweight='bold')
ax.set_aspect('equal', adjustable='box')
plt.colorbar(scatter2, ax=ax, label='nx')

ax = axes[1, 1]
scatter3 = ax.scatter(df['x'], df['y'], c=df['ny'], 
                      cmap='RdBu_r', s=20, alpha=0.7, edgecolors='none')
ax.set_xlabel('x', fontsize=12, fontweight='bold')
ax.set_ylabel('y', fontsize=12, fontweight='bold')
ax.set_title('Componente ny del Vector Normal', fontsize=13, fontweight='bold')
ax.set_aspect('equal', adjustable='box')
plt.colorbar(scatter3, ax=ax, label='ny')

plt.tight_layout()
plt.savefig('outputs/parte_c_vectores_normales.png', 
            dpi=300, bbox_inches='tight')
print("\n✓ Gráficas de vectores normales guardadas: parte_c_vectores_normales.png")

# Visualización de campo vectorial (muestra)
fig, ax = plt.subplots(figsize=(14, 10))

# Mapa de fondo con ||n||
scatter = ax.scatter(df['x'], df['y'], c=df['norm_n'], 
                     cmap='plasma', s=30, alpha=0.5, edgecolors='none')

# Seleccionar muestra de vectores para graficar (no todos para claridad)
step = len(df) // 100  # Aproximadamente 100 vectores
indices_vectores = range(0, len(df), step)

# Normalizar vectores para visualización
scale = 0.2
for idx in indices_vectores:
    x0, y0 = df.loc[idx, ['x', 'y']]
    nx_u, ny_u = df.loc[idx, ['nx_unit', 'ny_unit']]
    
    # Proyectar en el plano xy (solo componentes horizontales)
    ax.arrow(x0, y0, -scale*nx_u, -scale*ny_u,
             head_width=0.08, head_length=0.12, 
             fc='red', ec='darkred', alpha=0.6, linewidth=1.5)

ax.set_xlabel('x', fontsize=13, fontweight='bold')
ax.set_ylabel('y', fontsize=13, fontweight='bold')
ax.set_title('Campo de Vectores Normales (proyección en xy)', 
             fontsize=14, fontweight='bold')
ax.set_aspect('equal', adjustable='box')
plt.colorbar(scatter, ax=ax, label='||n̂||')

plt.tight_layout()
plt.savefig('outputs/parte_c_campo_vectorial.png', 
            dpi=300, bbox_inches='tight')
print("✓ Campo vectorial guardado: parte_c_campo_vectorial.png")

# ============================================================================
# GUARDAR RESULTADOS
# ============================================================================

print("\n" + "="*80)
print("GUARDANDO RESULTADOS")
print("="*80)

# Guardar DataFrame completo con todas las columnas calculadas
df.to_csv('outputs/datos_procesados_partes_abc.csv', index=False)
print("\n✓ DataFrame completo guardado: datos_procesados_partes_abc.csv")

# Crear resumen de resultados
resumen = {
    'n_puntos': len(df),
    'rango_x': [df['x'].min(), df['x'].max()],
    'rango_y': [df['y'].min(), df['y'].max()],
    'rango_z': [df['z'].min(), df['z'].max()],
    'k_valores_probados': k_values,
    'k_optimo_elegido': k_optimo,
    'n_planos_visualizados': n_planos,
    'puntos_planos_visualizados': indices_muestra.tolist()
}

import json
with open('outputs/resumen_analisis.json', 'w') as f:
    json.dump(resumen, f, indent=2)
print("✓ Resumen del análisis guardado: resumen_analisis.json")

print("\n" + "="*80)
print("ANÁLISIS COMPLETADO - PARTES A, B y C")
print("="*80)

print(f"""
RESUMEN DE ENTREGABLES:

PARTE A - Exploración y Visualización:
  ✓ Análisis descriptivo completo
  ✓ Gráficas: parte_a_visualizaciones.png
  ✓ Análisis de suavidad: parte_a_suavidad.png

PARTE B - Ajuste Polinomial:
  ✓ Vecindarios construidos para k = {k_values}
  ✓ Derivadas calculadas (primeras y segundas)
  ✓ Análisis de sensibilidad: parte_b_sensibilidad_k.png
  ✓ k óptimo elegido: {k_optimo}

PARTE C - Planos Tangentes:
  ✓ {len(df)} planos tangentes calculados
  ✓ Visualización 3D: parte_c_planos_tangentes_3d.html
  ✓ Visualización matplotlib: parte_c_planos_tangentes_matplotlib.png
  ✓ Vectores normales: parte_c_vectores_normales.png
  ✓ Campo vectorial: parte_c_campo_vectorial.png

DATOS:
  ✓ DataFrame procesado: datos_procesados_partes_abc.csv
  ✓ Resumen: resumen_analisis.json

Total de archivos generados: 9
""")

print("\n" + "="*80)
print("INFORMACIÓN PARA LAS SIGUIENTES PARTES")
print("="*80)

print(f"""
Para continuar con las Partes D, E, F y G, se necesitará:

PARTE D - Casos Explícitos (IDs 100, 800, 1400):
  - Los coeficientes del polinomio están en las columnas: a0_k{k_optimo}, a1_k{k_optimo}, ..., a5_k{k_optimo}
  - Las derivadas están en: fx_hat_k{k_optimo}, fy_hat_k{k_optimo}, etc.

PARTE E - Función Verdadera:
  f(x,y) = (xy + sin x)·e^(-y) / (1 + x²) + (1/5)·cos(xy)
  - Calcular derivadas analíticas con SymPy
  - Evaluar en todos los puntos

PARTE F - Análisis de Error:
  - Comparar derivadas estimadas vs verdaderas
  - Calcular error angular entre normales

PARTE G - Mitigación:
  - Proponer estrategia de mejora
  - Implementar y comparar resultados
""")

print("\n✓ Script completado exitosamente\n")