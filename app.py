import streamlit as st
import plotly.graph_objects as go
import numpy as np

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Para May 💜", page_icon="✨", layout="centered")

# Estilos para fondo oscuro y sin bordes
st.markdown("""
    <style>
    .stApp { background-color: #050014; color: white; }
    h1, h2, h3, p { text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='color: #DDA0DD; text-shadow: 0px 0px 10px #9B59B6;'>✨ Nuestra Galaxia ✨</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #B0C4DE;'>Gira la galaxia y haz zoom para encontrar los mensajes ocultos 👆</p>", unsafe_allow_html=True)

# --- 1. MATEMÁTICAS PARA LA GALAXIA BASE ---
num_stars = 3000
np.random.seed(42)
theta = np.random.uniform(0, 4 * np.pi, num_stars)
r = np.random.uniform(0, 100, num_stars)

x = r * np.cos(theta + r*0.1)
y = r * np.sin(theta + r*0.1)
z = np.random.normal(0, 3, num_stars) * (100 - r) / 100 

fig = go.Figure()

# Añadir la nube de estrellas moradas
fig.add_trace(go.Scatter3d(
    x=x, y=y, z=z,
    mode='markers',
    marker=dict(
        size=2,
        color=r, 
        colorscale='Purples', 
        opacity=0.6
    ),
    hoverinfo='none',
    showlegend=False
))

# --- 2. LOS MENSAJES OCULTOS (ESTRELLAS GIGANTES) ---
# Posiciones separadas en el espacio 3D para que tenga que buscar
special_x = [15, -25, 30, -10]
special_y = [20, 15, -25, -30]
special_z = [10, -15, 5, 20]

# Los textos que aparecerán flotando
textos_ocultos = [
    "💌 Lara Jean:<br>Te miro y te vuelves más real",
    "🌧️ Diario de una Pasión:<br>Quiero hacerlo porque te quiero a ti",
    "👣 A Dos Metros de Ti:<br>Solo quiero que estés a salvo",
    "💜 15-01-25 💜<br>Nuestro inicio"
]

# Añadir los textos flotantes al modelo 3D
fig.add_trace(go.Scatter3d(
    x=special_x, y=special_y, z=special_z,
    mode='markers+text',
    text=textos_ocultos,
    textposition="top center",
    textfont=dict(color='white', size=14),
    marker=dict(
        size=6, 
        color='white', # Estrellas blancas brillantes
        symbol='diamond', 
        opacity=1,
        line=dict(color='#FF00FF', width=2) # Borde neón
    ),
    hoverinfo='none',
    showlegend=False
))

# --- 3. DISEÑO DEL ESPACIO ---
fig.update_layout(
    scene=dict(
        xaxis=dict(showbackground=False, visible=False),
        yaxis=dict(showbackground=False, visible=False),
        zaxis=dict(showbackground=False, visible=False),
        bgcolor='#050014'
    ),
    paper_bgcolor='#050014',
    margin=dict(l=0, r=0, b=0, t=0),
    height=600 # Un poco más alto para que sea más inmersivo
)

# Mostrar el gráfico
st.plotly_chart(fig, use_container_width=True)

st.divider()
st.markdown("<p style='color: #DDA0DD;'>Explora cada rincón de este espacio, así como exploramos esta historia juntos.</p>", unsafe_allow_html=True)