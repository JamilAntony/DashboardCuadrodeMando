"""
COMPONENTES ADICIONALES PARA EL DASHBOARD
Widgets y elementos interactivos personalizados
"""

import streamlit as st
import plotly.graph_objects as go

def tarjeta_informativa(titulo, contenido, icono, color_gradiente):
    """
    Crea una tarjeta informativa con animación
    
    Args:
        titulo: Título de la tarjeta
        contenido: Contenido HTML o texto
        icono: Emoji o icono
        color_gradiente: Gradiente CSS
    """
    st.markdown(f"""
    <div style="
        background: {color_gradiente};
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        color: white;
        margin: 1rem 0;
        transition: all 0.3s ease;
        animation: fadeIn 1s ease-out;
    " onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">{icono}</div>
        <h3 style="text-align: center; margin-bottom: 1rem; font-weight: 600;">{titulo}</h3>
        <div style="text-align: center; font-size: 1.1rem; line-height: 1.6;">{contenido}</div>
    </div>
    """, unsafe_allow_html=True)


def barra_progreso_animada(valor, max_valor, etiqueta, color="#667eea"):
    """
    Crea una barra de progreso animada
    
    Args:
        valor: Valor actual
        max_valor: Valor máximo
        etiqueta: Texto descriptivo
        color: Color de la barra
    """
    porcentaje = (valor / max_valor) * 100
    
    st.markdown(f"""
    <div style="margin: 1rem 0;">
        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
            <span style="font-weight: 600; color: #667eea;">{etiqueta}</span>
            <span style="font-weight: 700; color: {color};">{valor:,} / {max_valor:,}</span>
        </div>
        <div style="
            background: #e0e0e0;
            border-radius: 20px;
            height: 25px;
            overflow: hidden;
            box-shadow: inset 0 2px 4px rgba(0,0,0,0.1);
        ">
            <div style="
                background: linear-gradient(90deg, {color} 0%, {color}dd 100%);
                width: {porcentaje}%;
                height: 100%;
                border-radius: 20px;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: 600;
                font-size: 0.85rem;
                transition: width 1.5s ease;
                animation: slideIn 1.5s ease-out;
            ">
                {porcentaje:.1f}%
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def contador_animado(numero, etiqueta, icono, color_gradiente):
    """
    Crea un contador con animación
    
    Args:
        numero: Número a mostrar
        etiqueta: Descripción
        icono: Emoji
        color_gradiente: Gradiente CSS
    """
    st.markdown(f"""
    <div style="
        background: {color_gradiente};
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 20px rgba(0,0,0,0.15);
        transition: all 0.3s ease;
    " onmouseover="this.style.transform='translateY(-10px)'" onmouseout="this.style.transform='translateY(0)'">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">{icono}</div>
        <div style="font-size: 3rem; font-weight: 700; margin-bottom: 0.5rem;">{numero:,}</div>
        <div style="font-size: 1rem; opacity: 0.9;">{etiqueta}</div>
    </div>
    """, unsafe_allow_html=True)


def gauge_chart(valor, titulo, rango_min=0, rango_max=100):
    """
    Crea un gráfico de velocímetro/gauge
    
    Args:
        valor: Valor actual
        titulo: Título del gauge
        rango_min: Valor mínimo
        rango_max: Valor máximo
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=valor,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': titulo, 'font': {'size': 24, 'color': '#667eea'}},
        delta={'reference': (rango_max - rango_min) / 2},
        gauge={
            'axis': {'range': [rango_min, rango_max], 'tickwidth': 1, 'tickcolor': "#667eea"},
            'bar': {'color': "#667eea"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "#667eea",
            'steps': [
                {'range': [rango_min, rango_max * 0.33], 'color': '#f093fb'},
                {'range': [rango_max * 0.33, rango_max * 0.66], 'color': '#764ba2'},
                {'range': [rango_max * 0.66, rango_max], 'color': '#667eea'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': rango_max * 0.9
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        height=300,
        font={'color': "#667eea", 'family': "Poppins"}
    )
    
    return fig


def timeline_horizontal(eventos):
    """
    Crea una línea de tiempo horizontal
    
    Args:
        eventos: Lista de diccionarios con 'fecha', 'titulo', 'descripcion'
    """
    html = """
    <div style="
        display: flex;
        overflow-x: auto;
        padding: 2rem 0;
        gap: 2rem;
    ">
    """
    
    colores = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#43e97b']
    
    for i, evento in enumerate(eventos):
        color = colores[i % len(colores)]
        html += f"""
        <div style="
            min-width: 250px;
            background: linear-gradient(135deg, {color} 0%, {color}dd 100%);
            padding: 1.5rem;
            border-radius: 15px;
            color: white;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            transition: all 0.3s ease;
        " onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            <div style="font-size: 0.9rem; opacity: 0.8; margin-bottom: 0.5rem;"> {evento['fecha']}</div>
            <div style="font-size: 1.2rem; font-weight: 700; margin-bottom: 0.5rem;">{evento['titulo']}</div>
            <div style="font-size: 0.9rem; opacity: 0.9;">{evento['descripcion']}</div>
        </div>
        """
    
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def badge_estilo(texto, color="#667eea"):
    """
    Crea un badge/etiqueta con estilo
    
    Args:
        texto: Texto del badge
        color: Color de fondo
    """
    return f"""
    <span style="
        background: {color};
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin: 0.2rem;
        box-shadow: 0 2px 5px rgba(0,0,0,0.15);
    ">{texto}</span>
    """


def alerta_personalizada(tipo, titulo, mensaje):
    """
    Crea una alerta personalizada
    
    Args:
        tipo: 'info', 'success', 'warning', 'error'
        titulo: Título de la alerta
        mensaje: Contenido del mensaje
    """
    colores = {
        'info': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'success': 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
        'warning': 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
        'error': 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)'
    }
    
    iconos = {
        'info': 'ℹ',
        'success': '',
        'warning': '',
        'error': ''
    }
    
    st.markdown(f"""
    <div style="
        background: {colores.get(tipo, colores['info'])};
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        animation: slideIn 0.5s ease-out;
    ">
        <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">{iconos.get(tipo, iconos['info'])} {titulo}</div>
        <div style="font-size: 1rem; opacity: 0.95; line-height: 1.5;">{mensaje}</div>
    </div>
    """, unsafe_allow_html=True)
