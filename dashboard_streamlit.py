"""
DASHBOARD EJECUTIVO - ANÁLISIS DE NOTICIAS
Sistema de Cuadro de Mando Interactivo con Streamlit
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import os

# ===========================
# CONFIGURACIÓN DE LA PÁGINA
# ===========================

st.set_page_config(
    page_title="Dashboard Ejecutivo - Noticias",
    page_icon=" ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Personalizado con Animaciones y Gradientes
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Animación de fade-in */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideIn {
        from { transform: translateX(-100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Header principal con gradiente animado */
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-size: 200% 200%;
        animation: gradient 4s ease infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        padding: 1rem;
        animation: fadeIn 1s ease-out;
    }
    
    /* Métricas con gradientes y hover */
    .stMetric {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid rgba(102, 126, 234, 0.2);
        transition: all 0.3s ease;
        animation: fadeIn 0.8s ease-out;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        border-color: rgba(102, 126, 234, 0.5);
    }
    
    /* Tabs con estilo moderno */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: linear-gradient(90deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 1rem;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        padding: 1rem 2rem;
        font-weight: 600;
        border-radius: 10px;
        transition: all 0.3s ease;
        background: white;
        border: 2px solid transparent;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        transform: scale(1.05);
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-color: #667eea;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* Sidebar con gradiente */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        animation: slideIn 0.5s ease-out;
    }
    
    section[data-testid="stSidebar"] .element-container * {
        color: white !important;
    }
    
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stSlider label {
        font-weight: 600;
        font-size: 1.1rem;
        color: white !important;
    }
    
    /* Selectbox y slider inputs con fondo oscuro */
    section[data-testid="stSidebar"] .stSelectbox > div > div,
    section[data-testid="stSidebar"] select {
        background-color: rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border: 2px solid rgba(255, 255, 255, 0.3) !important;
        border-radius: 10px !important;
        font-weight: 500 !important;
    }
    
    /* Opciones del dropdown */
    section[data-testid="stSidebar"] .stSelectbox option {
        background-color: #667eea !important;
        color: white !important;
    }
    
    /* Input de slider */
    section[data-testid="stSidebar"] .stSlider > div > div > div {
        color: white !important;
    }
    
    section[data-testid="stSidebar"] .stSlider input {
        color: white !important;
    }
    
    /* Botones con efectos */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.5);
        animation: pulse 0.5s ease;
    }
    
    /* Tarjetas de información */
    .info-card {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
        animation: fadeIn 1s ease-out;
        transition: all 0.3s ease;
    }
    
    .info-card:hover {
        transform: scale(1.02);
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.15);
    }
    
    /* DataFrames con estilo */
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        animation: fadeIn 0.8s ease-out;
    }
    
    /* Spinner personalizado */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Alerts con gradientes */
    .stAlert {
        border-radius: 15px;
        animation: slideIn 0.5s ease-out;
    }
    
    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stDownloadButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 6px 20px rgba(245, 87, 108, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# ===========================
# FUNCIONES DE CARGA DE DATOS
# ===========================

@st.cache_data
def cargar_datos():
    """Carga todos los archivos del Datamart"""
    try:
        ruta_base = "Datamart"
        
        # Cargar tabla de hechos
        hechos = pd.read_csv(f"{ruta_base}/powerbi_datos_principal.csv")
        
        # Renombrar columnas para consistencia
        hechos = hechos.rename(columns={
            'autor_y': 'autor',
            'origen_x': 'origen'
        })
        
        # Cargar dimensiones
        autores = pd.read_csv(f"{ruta_base}/powerbi_dim_autores.csv")
        origenes = pd.read_csv(f"{ruta_base}/powerbi_dim_origenes.csv")
        fechas = pd.read_csv(f"{ruta_base}/powerbi_dim_fechas.csv")
        
        return hechos, autores, origenes, fechas
    except Exception as e:
        st.error(f" Error al cargar datos: {e}")
        return None, None, None, None

# ===========================
# FUNCIONES DE MÉTRICAS Y KPIs
# ===========================

def calcular_kpis(hechos, autores, origenes):
    """Calcula los KPIs principales"""
    kpis = {
        'total_noticias': len(hechos),
        'autores_unicos': len(autores),
        'fuentes_activas': len(origenes),
        'tasa_imagenes': hechos['imagen_valida'].mean() * 100,
        'longitud_promedio': hechos['longitud_titulo'].mean(),
        'palabras_promedio': hechos['palabras_titulo'].mean(),
        'autor_top': autores.loc[autores['total_noticias'].idxmax(), 'autor'],
        'fuente_principal': origenes.loc[origenes['total_noticias'].idxmax(), 'origen']
    }
    return kpis

def mostrar_kpis_principales(kpis):
    """Muestra los KPIs en tarjetas visuales con animaciones"""
    col1, col2, col3, col4 = st.columns(4)
    
    # Gradientes diferentes para cada métrica
    gradientes = [
        "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
        "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
        "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"
    ]
    
    metricas = [
        {
            "label": " Total Noticias",
            "value": f"{kpis['total_noticias']:,}",
            "delta": "100% procesado",
            "icon": ""
        },
        {
            "label": " Autores Únicos",
            "value": kpis['autores_unicos'],
            "delta": f"{kpis['autores_unicos']/kpis['total_noticias']*100:.1f}% ratio",
            "icon": ""
        },
        {
            "label": " Fuentes Activas",
            "value": kpis['fuentes_activas'],
            "delta": "Diversificado",
            "icon": ""
        },
        {
            "label": " Calidad Imágenes",
            "value": f"{kpis['tasa_imagenes']:.1f}%",
            "delta": "Excelente" if kpis['tasa_imagenes'] > 90 else "Mejorable",
            "icon": ""
        }
    ]
    
    for col, metrica, gradiente in zip([col1, col2, col3, col4], metricas, gradientes):
        with col:
            st.markdown(f"""
            <div style="
                background: {gradiente};
                padding: 1.5rem;
                border-radius: 15px;
                text-align: center;
                color: white;
                box-shadow: 0 8px 20px rgba(0,0,0,0.15);
                transition: all 0.3s ease;
                animation: fadeIn 0.8s ease-out;
            ">
                <div style="font-size: 3rem; margin-bottom: 0.5rem;">{metrica['icon']}</div>
                <div style="font-size: 0.9rem; opacity: 0.9; font-weight: 500;">{metrica['label']}</div>
                <div style="font-size: 2.5rem; font-weight: 700; margin: 0.5rem 0;">{metrica['value']}</div>
                <div style="font-size: 0.85rem; opacity: 0.8;">{metrica['delta']}</div>
            </div>
            """, unsafe_allow_html=True)

# ===========================
# FUNCIONES DE VISUALIZACIÓN
# ===========================

def grafico_distribucion_fuentes(hechos):
    """Gráfico de torta - Distribución por fuente con colores gradientes"""
    dist_fuentes = hechos['origen'].value_counts()
    
    # Colores gradientes modernos
    colores = ['#667eea', '#f093fb', '#4facfe', '#43e97b', '#fa709a']
    
    fig = go.Figure(data=[go.Pie(
        labels=dist_fuentes.index,
        values=dist_fuentes.values,
        hole=0.5,
        marker={'colors': colores[:len(dist_fuentes)], 'line': {'color': 'white', 'width': 3}},
        textinfo='label+percent',
        textfont={'size': 15, 'color': 'white', 'family': 'Poppins'},
        hovertemplate='<b>%{label}</b><br>Noticias: %{value}<br>Porcentaje: %{percent}<extra></extra>',
        pull=[0.05] * len(dist_fuentes)
    )])
    
    fig.update_layout(
        title={
            'text': " Distribución de Noticias por Fuente",
            'font': {'size': 20, 'color': '#667eea', 'family': 'Poppins'}
        },
        height=450,
        showlegend=True,
        legend={
            'orientation': "h",
            'yanchor': "bottom",
            'y': -0.2,
            'xanchor': "center",
            'x': 0.5,
            'font': {'size': 12}
        },
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def grafico_top_autores(autores, top_n=15):
    """Gráfico de barras - Top autores con gradientes"""
    top_autores = autores.nlargest(top_n, 'total_noticias')
    
    fig = px.bar(
        top_autores,
        x='total_noticias',
        y='autor',
        orientation='h',
        title=f" Top {top_n} Autores Más Prolíficos",
        labels={'total_noticias': 'Cantidad de Noticias', 'autor': 'Autor'},
        color='total_noticias',
        color_continuous_scale=[[0, '#667eea'], [0.5, '#764ba2'], [1, '#f093fb']],
        text='total_noticias'
    )
    
    fig.update_traces(
        texttemplate='%{text}',
        textposition='outside',
        marker={'line': {'width': 2, 'color': 'white'}}
    )
    
    fig.update_layout(
        height=500,
        yaxis={'categoryorder':'total ascending'},
        title={'font': {'size': 20, 'color': '#667eea', 'family': 'Poppins'}},
        xaxis={'showgrid': True, 'gridcolor': 'rgba(102, 126, 234, 0.1)'},
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hovermode='y unified'
    )
    
    return fig

def grafico_calidad_fuentes(hechos):
    """Gráfico de barras - Calidad por fuente"""
    calidad = hechos.groupby('origen').agg({
        'imagen_valida': 'mean',
        'longitud_titulo': 'mean'
    }).reset_index()
    
    calidad['imagen_valida'] = calidad['imagen_valida'] * 100
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("% Imágenes Válidas", "Longitud Promedio Títulos")
    )
    
    fig.add_trace(
        go.Bar(x=calidad['origen'], y=calidad['imagen_valida'], 
               marker_color='lightseagreen', name="% Imágenes"),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=calidad['origen'], y=calidad['longitud_titulo'],
               marker_color='lightsalmon', name="Longitud Título"),
        row=1, col=2
    )
    
    fig.update_layout(height=400, showlegend=False, title_text=" Métricas de Calidad por Fuente")
    
    return fig

def grafico_distribucion_longitud(hechos):
    """Histograma - Distribución de longitud de títulos con gradiente"""
    fig = px.histogram(
        hechos,
        x='longitud_titulo',
        nbins=40,
        title=" Distribución de Longitud de Títulos",
        labels={'longitud_titulo': 'Caracteres', 'count': 'Frecuencia'},
        color_discrete_sequence=['#667eea']
    )
    
    # Agregar línea de promedio
    promedio = hechos['longitud_titulo'].mean()
    fig.add_vline(
        x=promedio,
        line_dash="dash",
        line_color="#f093fb",
        line_width=3,
        annotation={'text': f"Promedio: {promedio:.0f}", 'font': {'size': 14, 'color': '#f093fb', 'family': 'Poppins'}}
    )
    
    fig.update_traces(marker={'line': {'width': 1, 'color': 'white'}, 'opacity': 0.8})
    
    fig.update_layout(
        height=400,
        title={'font': {'size': 20, 'color': '#667eea', 'family': 'Poppins'}},
        xaxis={'showgrid': True, 'gridcolor': 'rgba(102, 126, 234, 0.1)'},
        yaxis={'showgrid': True, 'gridcolor': 'rgba(102, 126, 234, 0.1)'},
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hovermode='x unified'
    )
    
    return fig

def grafico_productividad_autor(hechos):
    """Boxplot - Distribución de productividad"""
    prod_autor = hechos.groupby('autor').size().reset_index(name='noticias')
    
    fig = px.box(
        prod_autor,
        y='noticias',
        title=" Distribución de Productividad por Autor",
        labels={'noticias': 'Noticias por Autor'},
        color_discrete_sequence=['#AB63FA']
    )
    
    fig.update_layout(height=400)
    
    return fig

def grafico_palabras_vs_longitud(hechos):
    """Scatter - Relación palabras vs longitud"""
    muestra = hechos.sample(min(500, len(hechos)))
    
    fig = px.scatter(
        muestra,
        x='palabras_titulo',
        y='longitud_titulo',
        color='origen',
        title=" Relación: Palabras vs Longitud de Títulos",
        labels={'palabras_titulo': 'Número de Palabras', 'longitud_titulo': 'Longitud (caracteres)'},
        opacity=0.6
    )
    
    fig.update_layout(height=400)
    
    return fig

# ===========================
# FUNCIÓN DE REPORTE
# ===========================

def generar_reporte_ejecutivo(kpis, hechos, autores, origenes):
    """Genera reporte ejecutivo en formato texto"""
    
    top_fuente = origenes.loc[origenes['total_noticias'].idxmax(), 'origen']
    top_autor = autores.loc[autores['total_noticias'].idxmax(), 'autor']
    
    reporte = f"""
     REPORTE EJECUTIVO - ANÁLISIS DE NOTICIAS
    {'='*60}
    Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    RESUMEN EJECUTIVO:
    • Total de noticias procesadas: {kpis['total_noticias']:,}
    • Fuentes activas: {kpis['fuentes_activas']}
    • Autores únicos: {kpis['autores_unicos']}
    • Tasa de calidad (imágenes válidas): {kpis['tasa_imagenes']:.1f}%
    
    MÉTRICAS DE CONTENIDO:
    • Longitud promedio títulos: {kpis['longitud_promedio']:.0f} caracteres
    • Palabras promedio por título: {kpis['palabras_promedio']:.1f}
    
    TOP PERFORMERS:
    • Fuente con mayor producción: {top_fuente}
    • Autor más activo: {top_autor}
    • Mejor calidad de imágenes: {origenes.loc[origenes['porcentaje_imagenes_validas'].idxmax(), 'origen']}
    
    DISTRIBUCIÓN POR FUENTE:
    """
    
    for _, row in origenes.iterrows():
        porcentaje = (row['total_noticias'] / kpis['total_noticias']) * 100
        reporte += f"    • {row['origen']}: {row['total_noticias']:,} noticias ({porcentaje:.1f}%)\n"
    
    reporte += f"""
    
    RECOMENDACIONES:
    • Mantener alto estándar de calidad de imágenes
    • Diversificar fuentes si es necesario
    • Analizar autores con baja producción
    • Monitorear tendencias de longitud de títulos
    
    {'='*60}
    """
    
    return reporte

# ===========================
# APLICACIÓN PRINCIPAL
# ===========================

def main():
    # Título principal
    st.markdown('<h1 class="main-header"> Dashboard Ejecutivo - Análisis de Noticias</h1>', 
                unsafe_allow_html=True)
    
    # Cargar datos
    with st.spinner(' Cargando datos del Datamart...'):
        hechos, autores, origenes, fechas = cargar_datos()
    
    if hechos is None:
        st.error("No se pudieron cargar los datos. Verifica la ruta del Datamart.")
        return
    
    st.success(f" Datos cargados exitosamente: {len(hechos):,} noticias procesadas")
    
    # Calcular KPIs
    kpis = calcular_kpis(hechos, autores, origenes)
    
    # ===========================
    # SIDEBAR - FILTROS
    # ===========================
    
    st.sidebar.header(" Filtros y Configuración")
    
    # Filtro por fuente
    fuentes_disponibles = ['Todas'] + list(hechos['origen'].unique())
    filtro_fuente = st.sidebar.selectbox(" Seleccionar Fuente:", fuentes_disponibles)
    
    # Filtro por autor (top 20)
    top_autores_list = ['Todos'] + list(autores.nlargest(20, 'total_noticias')['autor'].values)
    filtro_autor = st.sidebar.selectbox(" Seleccionar Autor:", top_autores_list)
    
    # Filtro de longitud de título
    st.sidebar.subheader(" Longitud de Título")
    rango_longitud = st.sidebar.slider(
        "Rango de caracteres:",
        int(hechos['longitud_titulo'].min()),
        int(hechos['longitud_titulo'].max()),
        (int(hechos['longitud_titulo'].min()), int(hechos['longitud_titulo'].max()))
    )
    
    # Aplicar filtros
    datos_filtrados = hechos.copy()
    
    if filtro_fuente != 'Todas':
        datos_filtrados = datos_filtrados[datos_filtrados['origen'] == filtro_fuente]
    
    if filtro_autor != 'Todos':
        datos_filtrados = datos_filtrados[datos_filtrados['autor'] == filtro_autor]
    
    datos_filtrados = datos_filtrados[
        (datos_filtrados['longitud_titulo'] >= rango_longitud[0]) &
        (datos_filtrados['longitud_titulo'] <= rango_longitud[1])
    ]
    
    # Mostrar número de registros filtrados con estilo
    st.sidebar.markdown(f"""
    <div style="
        background: linear-gradient(135deg, rgba(255,255,255,0.2) 0%, rgba(255,255,255,0.1) 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin-top: 1rem;
        border: 2px solid rgba(255,255,255,0.3);
    ">
        <div style="font-size: 0.9rem; opacity: 0.9;"> Registros Filtrados</div>
        <div style="font-size: 1.8rem; font-weight: 700; margin-top: 0.5rem;">{len(datos_filtrados):,}</div>
        <div style="font-size: 0.8rem; opacity: 0.8;">de {len(hechos):,} totales</div>
    </div>
    """, unsafe_allow_html=True)
    
    # ===========================
    # CONTENIDO PRINCIPAL - TABS
    # ===========================
    
    tab1, tab2, tab3, tab4 = st.tabs([" Dashboard General", " Análisis Detallado", 
                                        " Reportes", " Datos Crudos"])
    
    # TAB 1: DASHBOARD GENERAL
    with tab1:
        st.header(" KPIs Principales")
        mostrar_kpis_principales(kpis)
        
        st.markdown("---")
        
        # Primera fila de gráficos
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(grafico_distribucion_fuentes(datos_filtrados), use_container_width=True)
        
        with col2:
            st.plotly_chart(grafico_calidad_fuentes(datos_filtrados), use_container_width=True)
        
        # Segunda fila
        col3, col4 = st.columns(2)
        
        with col3:
            st.plotly_chart(grafico_distribucion_longitud(datos_filtrados), use_container_width=True)
        
        with col4:
            st.plotly_chart(grafico_productividad_autor(datos_filtrados), use_container_width=True)
    
    # TAB 2: ANÁLISIS DETALLADO
    with tab2:
        st.header(" Análisis Profundo")
        
        # Top autores con slider
        st.subheader(" Top Autores Más Prolíficos")
        n_autores = st.slider("Cantidad de autores a mostrar:", 5, 30, 15)
        st.plotly_chart(grafico_top_autores(autores, n_autores), use_container_width=True)
        
        st.markdown("---")
        
        # Análisis de correlación
        st.subheader(" Análisis de Correlación")
        st.plotly_chart(grafico_palabras_vs_longitud(datos_filtrados), use_container_width=True)
        
        # Estadísticas descriptivas
        st.subheader(" Estadísticas Descriptivas")
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Longitud de Títulos:**")
            st.dataframe(datos_filtrados['longitud_titulo'].describe(), use_container_width=True)
        
        with col2:
            st.write("**Palabras por Título:**")
            st.dataframe(datos_filtrados['palabras_titulo'].describe(), use_container_width=True)
    
    # TAB 3: REPORTES
    with tab3:
        st.header(" Reportes Ejecutivos")
        
        # Botón para generar reporte
        if st.button(" Generar Reporte Ejecutivo", type="primary"):
            reporte = generar_reporte_ejecutivo(kpis, datos_filtrados, autores, origenes)
            st.text_area(" Reporte Ejecutivo:", reporte, height=500)
            
            # Botón de descarga
            st.download_button(
                label=" Descargar Reporte",
                data=reporte,
                file_name=f"reporte_ejecutivo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        
        st.markdown("---")
        
        # Tabla de Top Autores
        st.subheader(" Top 20 Autores - Métricas Detalladas")
        top_20 = autores.nlargest(20, 'total_noticias')[
            ['autor', 'total_noticias', 'longitud_promedio_titulo', 'origen_principal']
        ].reset_index(drop=True)
        st.dataframe(top_20, use_container_width=True, height=400)
        
        # Tabla de Fuentes
        st.subheader(" Resumen de Fuentes")
        st.dataframe(origenes, use_container_width=True)
    
    # TAB 4: DATOS CRUDOS
    with tab4:
        st.header(" Exploración de Datos Crudos")
        
        # Selector de tabla
        tabla_seleccionada = st.selectbox(
            "Selecciona la tabla a visualizar:",
            ["Tabla de Hechos (Noticias)", "Dimensión Autores", "Dimensión Orígenes", "Dimensión Fechas"]
        )
        
        if tabla_seleccionada == "Tabla de Hechos (Noticias)":
            st.dataframe(datos_filtrados.head(100), use_container_width=True, height=500)
            st.info(f"Mostrando primeros 100 registros de {len(datos_filtrados):,} totales")
        
        elif tabla_seleccionada == "Dimensión Autores":
            st.dataframe(autores, use_container_width=True, height=500)
        
        elif tabla_seleccionada == "Dimensión Orígenes":
            st.dataframe(origenes, use_container_width=True, height=500)
        
        elif tabla_seleccionada == "Dimensión Fechas":
            st.dataframe(fechas, use_container_width=True, height=500)
        
        # Botón de descarga CSV
        if tabla_seleccionada == "Tabla de Hechos (Noticias)":
            csv = datos_filtrados.to_csv(index=False).encode('utf-8')
            st.download_button(
                label=" Descargar datos filtrados (CSV)",
                data=csv,
                file_name=f"datos_filtrados_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    
    # ===========================
    # FOOTER
    # ===========================
    
    st.markdown("---")
    st.markdown("""
    <div style='
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-size: 200% 200%;
        animation: gradient 4s ease infinite;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-top: 2rem;
    '>
        <div style='font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;'> Dashboard Ejecutivo v2.0</div>
        <div style='font-size: 1rem; opacity: 0.9;'>Análisis de Noticias Digitales | Powered by Streamlit </div>
        <div style='font-size: 0.85rem; opacity: 0.8; margin-top: 0.5rem;'>© 2025 - Diseñado con  para Inteligencia de Negocios</div>
    </div>
    """, unsafe_allow_html=True)

# ===========================
# EJECUTAR APLICACIÓN
# ===========================

if __name__ == "__main__":
    main()
