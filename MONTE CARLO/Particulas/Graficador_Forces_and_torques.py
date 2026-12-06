import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import numpy as np

# --- CONFIGURACIÓN FÍSICA ---
a_param, b_param, m_param = 2, 2, 2
LADO_ESPACIO = 7

# Cargar datos
try:
    df = pd.read_csv("Puntos.csv", skipinitialspace=True)
    tiempos_unicos = sorted(df['Tiempo'].unique())
except Exception as e:
    print(f"Error al cargar el CSV: {e}")
    exit()

# Función para generar la forma real de la superelipse
def get_superellipse(x0, y0, a, b, m):
    t = np.linspace(0, 2*np.pi, 200)
    cos_t, sin_t = np.cos(t), np.sin(t)
    x = x0 + a * np.sign(cos_t) * (np.abs(cos_t)**(2/m))
    y = y0 + b * np.sign(sin_t) * (np.abs(sin_t)**(2/m))
    return x, y

# Configuración de la Figura
fig, ax = plt.subplots(figsize=(9, 9))
plt.subplots_adjust(bottom=0.2)
ax.set_aspect('equal')
ax.set_xlim(-LADO_ESPACIO, LADO_ESPACIO)
ax.set_ylim(-LADO_ESPACIO, LADO_ESPACIO)
ax.grid(True, linestyle=':', alpha=0.6)

# --- Elementos Visuales Iniciales ---
puntos_mc, = ax.plot([], [], 'r.', markersize=1.5, alpha=0.4)
linea_p1, = ax.plot([], [], color='goldenrod', lw=2.5, label='Borde P1')
linea_p2, = ax.plot([], [], color='forestgreen', lw=2.5, label='Borde P2')
dot_p1, = ax.plot([], [], 'ko', markersize=5)
dot_p2, = ax.plot([], [], 'ko', markersize=5)
centroide_pt, = ax.plot([], [], 'bx', markersize=12, markeredgewidth=3, label='Centroide')

# --- INICIALIZAR EL VECTOR (FLECHA) ---
# Usamos Quiver para dibujar flechas vectoriales
vector_fuerza = ax.quiver([0], [0], [0], [0], angles='xy', scale_units='xy', scale=1,
                          color='blue', width=0.008, headwidth=4, label='Fuerza Normal (n)')

# Etiquetas de texto
time_label = ax.text(0.02, 0.96, '', transform=ax.transAxes, weight='bold')
dist_label = ax.text(0.02, 0.92, '', transform=ax.transAxes, color='purple')

ax.legend(loc='upper right', frameon=True)

# Función de Actualización del Slider
def update(val):
    idx = int(slider.val)
    t = tiempos_unicos[idx]
    snap = df[df['Tiempo'] == t]
    
    if not snap.empty:
        # 1. Nube de Intersección
        puntos_mc.set_data(snap['ValoresX'].dropna(), snap['ValoresY'].dropna())
        
        # 2. Posiciones Actuales
        x1, y1 = snap['Part_1.X'].iloc[0], snap['P_1.Y'].iloc[0]
        x2, y2 = snap['P_2.X'].iloc[0], snap['P_2.Y'].iloc[0]
        
        # 3. Formas Reales y Centros
        bx1, by1 = get_superellipse(x1, y1, a_param, b_param, m_param)
        bx2, by2 = get_superellipse(x2, y2, a_param, b_param, m_param)
        linea_p1.set_data(bx1, by1)
        linea_p2.set_data(bx2, by2)
        dot_p1.set_data([x1], [y1])
        dot_p2.set_data([x2], [y2])
        
        # 4. Centroide
        cx, cy = snap['ValoresCentroideX'].iloc[0], snap['ValorCentroideY'].iloc[0]
        centroide_pt.set_data([cx], [cy])
        
        # --- 5. ACTUALIZAR EL VECTOR DE FUERZA ---
        # Calculamos el versor normal n = (C1 - C2) / |C1 - C2|
        vec_c2c1_x = x1 - x2
        vec_c2c1_y = y1 - y2
        distancia = np.sqrt(vec_c2c1_x**2 + vec_c2c1_y**2)
        
        # Longitud visual fija para la flecha
        longitud_flecha = 1.5 
        
        # Si hay contacto, dibujamos la flecha naciendo en el centroide
        if distancia < (a_param + a_param) and distancia > 0:
            # Versor normal unitario nx, ny
            nx = vec_c2c1_x / distancia
            ny = vec_c2c1_y / distancia
            
            # Actualizar origen y dirección de la flecha
            vector_fuerza.set_offsets([cx, cy]) # Origen: Centroide
            vector_fuerza.set_UVC([nx * longitud_flecha], [ny * longitud_flecha]) # Dirección: n
            vector_fuerza.set_visible(True)
        else:
            # Ocultar la flecha si no hay contacto
            vector_fuerza.set_visible(False)
        
        # 6. Textos
        time_label.set_text(f'Tiempo: {t:.3f} s')
        dist_label.set_text(f'Distancia: {distancia:.3f} m')
        
        fig.canvas.draw_idle()

# Control Deslizante
ax_slider = plt.axes([0.25, 0.08, 0.5, 0.03], facecolor='lightgray')
slider = Slider(ax_slider, 'Paso ', 0, len(tiempos_unicos)-1, valinit=0, valfmt='%d')
slider.on_changed(update)

# Iniciar
update(0)

plt.show()