# 🚀 GUÍA RÁPIDA DE INICIO

## ⚡ Instalación Rápida (3 pasos)

### Paso 1: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 2: Verificar datos
```bash
python utilidades.py
```
Selecciona la opción `1` para validar la integridad de los datos.

### Paso 3: Iniciar dashboard

**Windows:**
```bash
iniciar_dashboard.bat
```

**Linux/Mac:**
```bash
chmod +x iniciar_dashboard.sh
./iniciar_dashboard.sh
```

**O directamente:**
```bash
streamlit run dashboard_streamlit.py
```

## 📱 Acceso al Dashboard

Una vez iniciado, abre tu navegador en:
```
http://localhost:8501
```

## 🎯 Funcionalidades Principales

### 1️⃣ Dashboard General (Tab 1)
- **KPIs en tiempo real:** Total noticias, autores, fuentes, calidad
- **Gráficos interactivos:** 
  - Distribución por fuente (torta)
  - Calidad por fuente (barras)
  - Distribución de longitud de títulos (histograma)
  - Productividad por autor (boxplot)

### 2️⃣ Análisis Detallado (Tab 2)
- **Top N autores:** Configurable con slider (5-30)
- **Correlación:** Palabras vs longitud de títulos
- **Estadísticas descriptivas:** Tablas detalladas

### 3️⃣ Reportes (Tab 3)
- **Generar reporte ejecutivo:** Botón automático
- **Descargar TXT:** Con timestamp
- **Tablas detalladas:** Top 20 autores y resumen de fuentes

### 4️⃣ Datos Crudos (Tab 4)
- **Exploración de tablas:** Hechos, Autores, Orígenes, Fechas
- **Exportar CSV:** Datos filtrados

## 🔧 Filtros Disponibles (Sidebar)

1. **Fuente:** Selecciona una fuente específica o "Todas"
2. **Autor:** Elige entre los top 20 autores o "Todos"
3. **Longitud de título:** Slider de rango de caracteres

💡 **Tip:** Los filtros se aplican automáticamente y el contador muestra registros filtrados.

## 📊 Interactividad de Gráficos (Plotly)

Todos los gráficos son interactivos:
- **Zoom:** Click y arrastra
- **Pan:** Shift + click y arrastra
- **Hover:** Pasa el mouse para ver detalles
- **Leyenda:** Click para ocultar/mostrar series
- **Exportar:** Botón de cámara en la esquina

## 🛠️ Utilidades Adicionales

### Validar integridad de datos:
```bash
python utilidades.py
```

Opciones disponibles:
1. Validar integridad del Datamart
2. Generar reporte completo
3. Generar estadísticas detalladas (CSV)
4. Ejecutar todas las opciones
5. Salir

### Generar reportes automáticos:
Los reportes se generan con timestamp:
- `reporte_completo_YYYYMMDD_HHMMSS.txt`
- `estadisticas_autores_YYYYMMDD.csv`
- `estadisticas_fuentes_YYYYMMDD.csv`

## 🔄 Actualizar Datos

Para actualizar los datos del dashboard:

1. Reemplaza los archivos CSV en `Datamart/`
2. El dashboard detecta automáticamente los cambios
3. Recarga la página (F5) o usa el botón de Streamlit

## 🎨 Personalización

### Cambiar colores del tema:
Edita `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"  # Color principal
backgroundColor = "#ffffff"  # Fondo
```

### Modificar puerto:
En `config.toml`:
```toml
[server]
port = 8501  # Cambia el puerto
```

## 📝 Atajos de Teclado

| Atajo | Acción |
|-------|--------|
| `R` | Recargar aplicación |
| `C` | Limpiar caché |
| `Ctrl+C` | Detener servidor (terminal) |

## 🐛 Solución de Problemas

### ❌ Error: "FileNotFoundError"
**Solución:** Verifica que `Datamart/` tenga los 4 archivos CSV.

### ❌ Error: "ModuleNotFoundError"
**Solución:** 
```bash
pip install -r requirements.txt
```

### ❌ Dashboard no actualiza
**Solución:** 
- Click en "Always rerun" en Streamlit
- O presiona `R` en el navegador

### ❌ Puerto ocupado
**Solución:** 
```bash
streamlit run dashboard_streamlit.py --server.port 8502
```

## 📚 Documentación Completa

Para más detalles, consulta `README.md`

## 💡 Tips de Uso

1. **Exporta reportes regularmente** para análisis histórico
2. **Usa filtros combinados** para insights específicos
3. **Interactúa con los gráficos** para descubrir patrones
4. **Compara métricas** entre fuentes y autores
5. **Descarga CSV** para análisis en Excel/Python

## 🆘 Soporte

Para problemas o sugerencias:
1. Revisa la documentación en `README.md`
2. Ejecuta `python utilidades.py` para validar datos
3. Verifica los logs en la terminal de Streamlit

---

**¡Listo para analizar! 🚀📊**
