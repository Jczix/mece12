# Instrucciones para crear el reporte en Power BI

## Archivos generados

1. **datos_mecenazgo_powerbi.csv** - Datos expandidos (1 fila por tipo de intervencion por entidad). Ideal para Power BI.
2. **datos_mecenazgo_resumen.csv** - Datos resumidos con todas las columnas calculadas.
3. **dashboard.html** - Dashboard web interactivo (abrir en navegador).

---

## Paso a Paso en Power BI Desktop

### 1. Importar los datos

1. Abrir **Power BI Desktop**
2. Click en **Obtener datos** > **Texto/CSV**
3. Seleccionar el archivo `datos_mecenazgo_powerbi.csv`
4. En la ventana de vista previa, verificar que las columnas se vean correctamente
5. Click en **Cargar**

### 2. Verificar tipos de datos

En la vista de **Modelo**, verificar que:
- `Cantidad_Intervenciones` sea tipo **Numero entero**
- `Monto_Total` sea tipo **Numero decimal**
- `Poblacion_Alcanzada_Total` sea tipo **Numero decimal**
- `Poblacion_Municipio` sea tipo **Numero entero**
- Las demas columnas de texto sean tipo **Texto**

### 3. Crear las visualizaciones

#### Pagina 1: Vista General

**KPIs (Tarjetas)**:
- Tarjeta: Suma de `Cantidad_Intervenciones` (Total Intervenciones)
- Tarjeta: Suma de `Monto_Total` (Monto Total Invertido)
- Tarjeta: Suma de `Poblacion_Alcanzada_Total` (Poblacion Alcanzada)

**Grafico de Dona**: Intervenciones por Tipo
- Leyenda: `Tipo_Intervencion`
- Valores: Suma de `Cantidad_Intervenciones`

**Grafico de Barras Horizontal**: Monto por Provincia
- Eje Y: `Provincia`
- Eje X: Suma de `Monto_Total`
- Filtro: `Nivel` = "Municipio"

**Grafico de Barras**: Poblacion Alcanzada por Provincia
- Eje X: `Provincia`
- Eje Y: Suma de `Poblacion_Alcanzada_Total`
- Filtro: `Nivel` = "Municipio"

#### Pagina 2: Detalle por Municipio

**Tabla**:
- Columnas: `Entidad`, `Provincia`, `Region`, `Macro_Region`, `Tipo_Intervencion`, `Cantidad_Intervenciones`, `Monto_Total`, `Poblacion_Alcanzada_Total`

**Matriz (Drill-down)**:
- Filas: `Macro_Region` > `Region` > `Provincia` > `Entidad`
- Valores: Suma de `Monto_Total`, Suma de `Poblacion_Alcanzada_Total`

### 4. Agregar Filtros (Slicers)

Agregar los siguientes slicers a cada pagina:
1. **Slicer de Macro Region**: Campo `Macro_Region`
2. **Slicer de Region**: Campo `Region`
3. **Slicer de Provincia**: Campo `Provincia`
4. **Slicer de Tipo de Intervencion**: Campo `Tipo_Intervencion`
5. **Slicer de Nivel**: Campo `Nivel`

### 5. Formato y Tema

- Aplicar el tema **Alto contraste oscuro** para un look similar al dashboard web
- O crear un tema personalizado con:
  - Fondo: #0f1923
  - Primario: #3498db
  - Secundario: #2ecc71
  - Acento: #e67e22

### 6. Publicar

1. **Archivo** > **Publicar** > **Publicar en Power BI**
2. Seleccionar el espacio de trabajo destino
3. Una vez publicado, acceder desde https://app.powerbi.com
4. Crear un **Dashboard** fijando las visualizaciones

---

## Columnas disponibles en el CSV

| Columna | Descripcion |
|---------|-------------|
| Entidad | Nombre del municipio, provincia, region o macro region |
| Nivel | Municipio, Provincia, Region o Macro Region |
| Macro_Region | Cibao, Suroeste o Sureste |
| Region | Sub-region geografica |
| Provincia | Provincia de la entidad |
| Poblacion_Municipio | Poblacion total de la entidad |
| Area_km2 | Area en km cuadrados |
| Densidad | Densidad poblacional |
| Tipo_Intervencion | Tipo 1, 2, 3 o 4 |
| Cantidad_Intervenciones | Numero de intervenciones de ese tipo |
| Inversion_Promedio_Unitaria | Costo promedio por intervencion |
| Monto_Total | Monto total invertido |
| Poblacion_Alcanzada_Unitaria | Poblacion alcanzada por intervencion |
| Poblacion_Alcanzada_Total | Poblacion total alcanzada |

## Referencia de Tipos de Intervencion

| Tipo | Inversion Promedio | Poblacion Alcanzada |
|------|-------------------|---------------------|
| Tipo 1 | RD$600,000 | 1,800 personas |
| Tipo 2 | RD$1,200,000 | 3,700 personas |
| Tipo 3 | RD$2,400,000 | 7,200 personas |
| Tipo 4 | RD$3,600,000 | 15,000 personas |
