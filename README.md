# 📊 Dashboard Ejecutivo - Análisis de Noticias

Dashboard interactivo profesional desarrollado con Streamlit para análisis de noticias digitales con arquitectura de Datamart tipo Estrella.

## 🚀 Características Principales

### ✨ Funcionalidades Implementadas

1. **Dashboard General**
   - KPIs principales en tiempo real
   - Distribución de noticias por fuente (gráfico de torta)
   - Métricas de calidad por fuente
   - Distribución de longitud de títulos
   - Análisis de productividad por autor

2. **Análisis Detallado**
   - Top N autores más prolíficos (configurable)
   - Análisis de correlación palabras vs longitud
   - Estadísticas descriptivas completas
   - Visualizaciones interactivas con Plotly

3. **Sistema de Reportes**
   - Generación automática de reportes ejecutivos
   - Exportación a TXT con timestamp
   - Tablas detalladas de métricas por autor
   - Resumen de fuentes

4. **Exploración de Datos**
   - Visualización de tablas de hechos y dimensiones
   - Exportación de datos filtrados a CSV
   - Búsqueda y filtrado avanzado

### 🔧 Filtros Interactivos

- **Por Fuente:** Selección de fuente específica o todas
- **Por Autor:** Top 20 autores más prolíficos
- **Por Longitud:** Rango de caracteres de títulos (slider)
- Contador dinámico de registros filtrados

## 📦 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd DadhboardCuadroMando
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Verificar estructura de archivos

Asegúrate de tener esta estructura:

```
DadhboardCuadroMando/
│
├── dashboard_streamlit.py          # Aplicación principal
├── requirements.txt                # Dependencias
├── README.md                       # Documentación
│
└── Datamart/                       # Carpeta con datos
    ├── powerbi_datos_principal.csv
    ├── powerbi_dim_autores.csv
    ├── powerbi_dim_origenes.csv
    └── powerbi_dim_fechas.csv
```

## 🎯 Uso

### Ejecutar el dashboard:

```bash
streamlit run dashboard_streamlit.py
```

El dashboard se abrirá automáticamente en tu navegador en `http://localhost:8501`

### Navegación:

1. **Sidebar (Izquierda):** Aplica filtros y configuraciones
2. **Tabs Principales:**
   - 📊 **Dashboard General:** Vista ejecutiva con KPIs
   - 📈 **Análisis Detallado:** Visualizaciones profundas
   - 📋 **Reportes:** Generación de reportes ejecutivos
   - 🔍 **Datos Crudos:** Exploración de tablas

## 📊 KPIs Principales

| KPI | Descripción |
|-----|-------------|
| 📰 Total Noticias | Cantidad total de noticias procesadas |
| ✍️ Autores Únicos | Número de autores distintos |
| 📡 Fuentes Activas | Cantidad de fuentes de noticias |
| 🖼️ Calidad Imágenes | Porcentaje de imágenes válidas |
| 📏 Longitud Promedio | Caracteres promedio por título |
| 📝 Palabras Promedio | Palabras promedio por título |

## 🎨 Mejoras Implementadas vs Colab

### ✅ Nuevas Características:

1. **Interactividad Completa:**
   - Filtros dinámicos en sidebar
   - Actualización en tiempo real
   - Gráficos interactivos con Plotly (zoom, hover, selección)

2. **Diseño Profesional:**
   - CSS personalizado con gradientes
   - Tarjetas de métricas con estilo
   - Layout responsive multi-columna

3. **Funcionalidades Avanzadas:**
   - Descarga de reportes con timestamp
   - Exportación CSV de datos filtrados
   - Selector de cantidad de autores (slider)
   - Múltiples tabs organizados

4. **Performance:**
   - Cache de datos con `@st.cache_data`
   - Carga optimizada de archivos
   - Manejo de errores robusto

5. **Visualizaciones Mejoradas:**
   - Gráficos Plotly en lugar de Matplotlib
   - Subplots con métricas combinadas
   - Colores profesionales y consistentes

## 🔄 Actualizaciones de Datos

Para actualizar los datos del dashboard:

1. Reemplaza los archivos CSV en la carpeta `Datamart/`
2. El dashboard detectará automáticamente los cambios
3. Usa el botón de recarga del navegador (F5) o reinicia Streamlit

## 📝 Estructura del Código

```python
# Módulos principales:
- Configuración de página y CSS
- Funciones de carga de datos (@cache)
- Cálculo de KPIs
- Funciones de visualización (Plotly)
- Generación de reportes
- Aplicación principal con tabs
```

## 🐛 Solución de Problemas

### Error: "FileNotFoundError"
- Verifica que la carpeta `Datamart/` exista
- Confirma que los 4 archivos CSV estén presentes

### Error: "ModuleNotFoundError"
- Ejecuta: `pip install -r requirements.txt`

### El dashboard no se actualiza:
- Usa el botón "Always rerun" en Streamlit
- O presiona 'R' en la ventana del navegador

## 📈 Próximas Mejoras Sugeridas

- [ ] Integración con base de datos SQL
- [ ] Filtros de fecha/temporales
- [ ] Análisis de tendencias temporales
- [ ] Predicciones con ML
- [ ] Sistema de alertas automáticas
- [ ] Exportación a PDF de reportes

## 🤝 Contribuciones

Este dashboard fue desarrollado como parte del curso de Inteligencia de Negocios (Ciclo 8).

## 📄 Licencia

Proyecto académico - Uso educativo

---

**Desarrollado con ❤️ usando Streamlit y Plotly**
