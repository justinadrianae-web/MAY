import streamlit as st
import plotly.graph_objects as go
import numpy as np

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Para May 💜", page_icon="✨", layout="centered")

# Estilos para fondo oscuro
st.markdown("""
    <style>
    .stApp { background-color: #050014; color: white; }
    h1, h2, h3, p { text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='color: #DDA0DD; text-shadow: 0px 0px 10px #9B59B6;'>✨ Nuestra Galaxia ✨</h1>", unsafe_allow_html=True)
st.markdown("### 📅 15 - 01 - 25")
st.markdown("<p style='color: #B0C4DE;'>Gira la galaxia morada con tu dedo o ratón 👆</p>", unsafe_allow_html=True)

# --- MATEMÁTICAS PARA LA GALAXIA 3D ---
# Generamos 3000 estrellas en forma de espiral
num_stars = 3000
np.random.seed(42) # Para que siempre tenga la misma forma
theta = np.random.uniform(0, 4 * np.pi, num_stars)
r = np.random.uniform(0, 100, num_stars)

# Fórmulas paramétricas para la espiral en 3D
x = r * np.cos(theta + r*0.1)
y = r * np.sin(theta + r*0.1)
z = np.random.normal(0, 3, num_stars) * (100 - r) / 100 # Más plano en las orillas

# Crear el gráfico 3D
fig = go.Figure(data=[go.Scatter3d(
    x=x, y=y, z=z,
    mode='markers',
    marker=dict(
        size=2,
        color=r, # El color cambia según la distancia al centro
        colorscale='Purples', # ¡El color favorito!
        opacity=0.8
    ),
    hoverinfo='none' # Para que no salgan números al pasar el ratón
)])

# Quitar ejes y fondo para que parezca el espacio
fig.update_layout(
    scene=dict(
        xaxis=dict(showbackground=False, visible=False),
        yaxis=dict(showbackground=False, visible=False),
        zaxis=dict(showbackground=False, visible=False),
        bgcolor='#050014'
    ),
    paper_bgcolor='#050014',
    margin=dict(l=0, r=0, b=0, t=0),
    height=400
)

# Mostrar el gráfico 3D en la página
st.plotly_chart(fig, use_container_width=True)

st.divider()

# --- LOS RECUERDOS ---
st.markdown("### 🎬 Las estrellas de nuestra historia")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<h4 style='color: #DDA0DD;'>💌 Lara Jean</h4>", unsafe_allow_html=True)
    st.write("“Dicen que si miras algo con suficiente atención, desaparece. Pero yo te miro y te vuelves más real.”")

with col2:
    st.markdown("<h4 style='color: #DDA0DD;'>🌧️ El Diario de una Pasión</h4>", unsafe_allow_html=True)
    st.write("“No será fácil, será muy difícil. Y tendremos que trabajar en esto cada día, pero quiero hacerlo porque te quiero a ti.”")

with col3:
    st.markdown("<h4 style='color: #DDA0DD;'>👣 A Dos Metros de Ti</h4>", unsafe_allow_html=True)
    st.write("“Te amo tanto que solo quiero que estés a salvo, incluso si eso significa no estar cerca de ti.”")