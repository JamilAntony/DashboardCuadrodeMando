# 🧩 EJEMPLOS DE EXTENSIÓN DEL DASHBOARD

Este archivo contiene ejemplos de código para agregar nuevas funcionalidades al dashboard.

## 📊 Ejemplo 1: Agregar Nuevo Gráfico de Tendencias

```python
def grafico_tendencia_temporal(hechos):
    """Gráfico de tendencia temporal de publicaciones"""
    # Convertir fechas
    hechos['fecha_dt'] = pd.to_datetime(hechos['fecha'], format='%d:%Y-%m-%d %H:%M', errors='coerce')
    
    # Agrupar por fecha
    tendencia = hechos.groupby(hechos['fecha_dt'].dt.date).size().reset_index(name='cantidad')
    
    fig = px.line(
        tendencia,
        x='fecha_dt',
        y='cantidad',
        title="📈 Tendencia de Publicaciones en el Tiempo",
        labels={'fecha_dt': 'Fecha', 'cantidad': 'Número de Noticias'}
    )
    
    fig.update_traces(line_color='#1f77b4', line_width=3)
    fig.update_layout(height=400)
    
    return fig

# Agregar en Tab 2 (Análisis Detallado):
st.plotly_chart(grafico_tendencia_temporal(datos_filtrados), use_container_width=True)
```

## 🔍 Ejemplo 2: Análisis de Palabras Clave

```python
from collections import Counter
import re

def analizar_palabras_clave(hechos, top_n=20):
    """Analiza las palabras más frecuentes en títulos"""
    # Palabras a excluir
    stop_words = {'de', 'la', 'el', 'y', 'en', 'a', 'los', 'las', 'del', 'por', 
                  'para', 'con', 'un', 'una', 'su', 'que', 'al', 'lo'}
    
    # Extraer todas las palabras
    palabras = []
    for titulo in hechos['titulo'].dropna():
        palabras_titulo = re.findall(r'\b\w+\b', titulo.lower())
        palabras.extend([p for p in palabras_titulo if p not in stop_words and len(p) > 3])
    
    # Contar frecuencias
    contador = Counter(palabras)
    top_palabras = pd.DataFrame(contador.most_common(top_n), 
                                 columns=['palabra', 'frecuencia'])
    
    # Crear gráfico
    fig = px.bar(
        top_palabras,
        x='frecuencia',
        y='palabra',
        orientation='h',
        title=f"🔤 Top {top_n} Palabras Más Frecuentes en Títulos",
        color='frecuencia',
        color_continuous_scale='Viridis'
    )
    
    fig.update_layout(height=600, yaxis={'categoryorder':'total ascending'})
    
    return fig

# Agregar en Tab 2:
st.subheader("🔍 Análisis de Palabras Clave")
st.plotly_chart(analizar_palabras_clave(datos_filtrados), use_container_width=True)
```

## 🎯 Ejemplo 3: KPIs con Comparación Temporal

```python
def kpis_con_comparacion(hechos_actual, hechos_anterior):
    """Muestra KPIs con comparación respecto a período anterior"""
    
    kpi_actual = {
        'total': len(hechos_actual),
        'calidad': hechos_actual['imagen_valida'].mean() * 100,
        'longitud': hechos_actual['longitud_titulo'].mean()
    }
    
    kpi_anterior = {
        'total': len(hechos_anterior),
        'calidad': hechos_anterior['imagen_valida'].mean() * 100,
        'longitud': hechos_anterior['longitud_titulo'].mean()
    }
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        delta_total = kpi_actual['total'] - kpi_anterior['total']
        st.metric(
            "Total Noticias",
            f"{kpi_actual['total']:,}",
            delta=f"{delta_total:+,}"
        )
    
    with col2:
        delta_calidad = kpi_actual['calidad'] - kpi_anterior['calidad']
        st.metric(
            "Calidad Imágenes",
            f"{kpi_actual['calidad']:.1f}%",
            delta=f"{delta_calidad:+.1f}%"
        )
    
    with col3:
        delta_longitud = kpi_actual['longitud'] - kpi_anterior['longitud']
        st.metric(
            "Longitud Promedio",
            f"{kpi_actual['longitud']:.0f} chars",
            delta=f"{delta_longitud:+.0f}"
        )
```

## 📱 Ejemplo 4: Tabla Interactiva con Búsqueda

```python
def tabla_noticias_interactiva(hechos):
    """Tabla de noticias con búsqueda y filtros"""
    
    # Búsqueda por texto
    busqueda = st.text_input("🔍 Buscar en títulos:", "")
    
    # Filtrar por búsqueda
    if busqueda:
        mask = hechos['titulo'].str.contains(busqueda, case=False, na=False)
        datos_mostrar = hechos[mask]
    else:
        datos_mostrar = hechos
    
    # Seleccionar columnas a mostrar
    columnas = st.multiselect(
        "Selecciona columnas:",
        ['titulo', 'autor', 'origen', 'longitud_titulo', 'palabras_titulo', 'imagen_valida'],
        default=['titulo', 'autor', 'origen']
    )
    
    # Mostrar tabla
    st.dataframe(
        datos_mostrar[columnas].head(100),
        use_container_width=True,
        height=500
    )
    
    st.info(f"Mostrando {min(100, len(datos_mostrar)):,} de {len(datos_mostrar):,} resultados")

# Agregar en Tab 4 (Datos Crudos):
st.subheader("🔍 Búsqueda Avanzada")
tabla_noticias_interactiva(hechos)
```

## 🌡️ Ejemplo 5: Medidor de Rendimiento (Gauge)

```python
def crear_gauge_calidad(valor, titulo="Calidad"):
    """Crea un medidor tipo velocímetro"""
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=valor,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': titulo},
        delta={'reference': 80},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 80], 'color': "gray"},
                {'range': [80, 100], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(height=300)
    
    return fig

# Usar en Tab 1:
col1, col2, col3 = st.columns(3)

with col1:
    st.plotly_chart(
        crear_gauge_calidad(kpis['tasa_imagenes'], "Calidad Imágenes"),
        use_container_width=True
    )
```

## 🔔 Ejemplo 6: Sistema de Alertas

```python
def verificar_alertas(hechos, autores):
    """Sistema de alertas para anomalías"""
    
    alertas = []
    
    # Alerta: Calidad baja
    tasa_imagenes = hechos['imagen_valida'].mean() * 100
    if tasa_imagenes < 90:
        alertas.append({
            'tipo': 'warning',
            'mensaje': f"⚠️ Calidad de imágenes bajo umbral: {tasa_imagenes:.1f}%"
        })
    
    # Alerta: Título muy largo
    long_promedio = hechos['longitud_titulo'].mean()
    if long_promedio > 100:
        alertas.append({
            'tipo': 'info',
            'mensaje': f"ℹ️ Títulos muy largos (promedio: {long_promedio:.0f} caracteres)"
        })
    
    # Alerta: Concentración de autores
    top_autor_pct = (autores['total_noticias'].max() / len(hechos)) * 100
    if top_autor_pct > 30:
        alertas.append({
            'tipo': 'warning',
            'mensaje': f"⚠️ Alta concentración: un autor representa {top_autor_pct:.1f}% del contenido"
        })
    
    # Mostrar alertas
    if alertas:
        st.subheader("🔔 Alertas del Sistema")
        for alerta in alertas:
            if alerta['tipo'] == 'warning':
                st.warning(alerta['mensaje'])
            else:
                st.info(alerta['mensaje'])
    else:
        st.success("✅ No hay alertas. Todos los indicadores están en rangos normales.")

# Agregar al inicio de Tab 1:
verificar_alertas(datos_filtrados, autores)
```

## 📊 Ejemplo 7: Exportar a Excel con Formato

```python
from io import BytesIO
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

def exportar_excel_formateado(hechos, autores, origenes):
    """Exporta datos a Excel con formato profesional"""
    
    output = BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Hoja 1: Resumen
        resumen = pd.DataFrame({
            'Métrica': ['Total Noticias', 'Autores Únicos', 'Fuentes Activas', 
                       'Calidad Imágenes (%)', 'Longitud Promedio'],
            'Valor': [len(hechos), len(autores), len(origenes),
                     f"{hechos['imagen_valida'].mean() * 100:.1f}",
                     f"{hechos['longitud_titulo'].mean():.0f}"]
        })
        resumen.to_excel(writer, sheet_name='Resumen', index=False)
        
        # Hoja 2: Top Autores
        top_autores = autores.nlargest(20, 'total_noticias')
        top_autores.to_excel(writer, sheet_name='Top Autores', index=False)
        
        # Hoja 3: Datos Completos (muestra)
        hechos.head(1000).to_excel(writer, sheet_name='Noticias', index=False)
        
        # Aplicar formato
        workbook = writer.book
        for sheet in workbook.worksheets:
            for cell in sheet[1]:  # Primera fila (encabezados)
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill(start_color="1F77B4", end_color="1F77B4", fill_type="solid")
                cell.alignment = Alignment(horizontal="center")
    
    output.seek(0)
    return output

# Agregar botón en Tab 3:
if st.button("📊 Exportar Excel Formateado"):
    excel_data = exportar_excel_formateado(datos_filtrados, autores, origenes)
    st.download_button(
        label="💾 Descargar Excel",
        data=excel_data,
        file_name=f"reporte_ejecutivo_{datetime.now().strftime('%Y%m%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
```

## 🎨 Ejemplo 8: Gráfico de Heatmap de Actividad

```python
def heatmap_actividad_autor_fuente(hechos):
    """Heatmap de noticias por autor y fuente"""
    
    # Crear matriz de actividad
    matriz = hechos.groupby(['autor', 'origen']).size().reset_index(name='cantidad')
    matriz_pivot = matriz.pivot(index='autor', columns='origen', values='cantidad').fillna(0)
    
    # Seleccionar top 15 autores
    top_autores_idx = matriz_pivot.sum(axis=1).nlargest(15).index
    matriz_top = matriz_pivot.loc[top_autores_idx]
    
    fig = px.imshow(
        matriz_top,
        labels=dict(x="Fuente", y="Autor", color="Noticias"),
        title="🔥 Heatmap: Actividad por Autor y Fuente",
        color_continuous_scale='YlOrRd'
    )
    
    fig.update_layout(height=500)
    
    return fig

# Agregar en Tab 2:
st.plotly_chart(heatmap_actividad_autor_fuente(datos_filtrados), use_container_width=True)
```

## 💡 Tips para Agregar Estas Funcionalidades

1. **Copia el código** del ejemplo deseado
2. **Pégalo** en `dashboard_streamlit.py` después de las funciones existentes
3. **Llama la función** en el tab apropiado
4. **Reinicia Streamlit** (presiona 'R' en el navegador)

## 🔗 Recursos Adicionales

- **Streamlit Docs:** https://docs.streamlit.io/
- **Plotly Python:** https://plotly.com/python/
- **Pandas:** https://pandas.pydata.org/docs/

---

**¡Personaliza tu dashboard! 🚀**
