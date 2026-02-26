# =============================================================================
# SCRIPT PARA POWER BI - Obtener datos > Script de Python
# =============================================================================
# Este script se puede pegar directamente en Power BI Desktop:
# Obtener datos > Mas... > Script de Python
#
# Genera un DataFrame que Power BI importa automaticamente como tabla.
# =============================================================================

import pandas as pd
import os

# Ruta del archivo CSV (ajustar si es necesario)
csv_path = os.path.join(os.path.expanduser("~"), "Desktop", "mece12", "datos_mecenazgo_powerbi.csv")

# Cargar datos
dataset = pd.read_csv(csv_path, encoding='utf-8-sig')

# Asegurar tipos correctos
dataset['Cantidad_Intervenciones'] = dataset['Cantidad_Intervenciones'].astype(int)
dataset['Monto_Total'] = dataset['Monto_Total'].astype(float)
dataset['Poblacion_Alcanzada_Total'] = dataset['Poblacion_Alcanzada_Total'].astype(float)
dataset['Poblacion_Municipio'] = pd.to_numeric(dataset['Poblacion_Municipio'], errors='coerce').fillna(0).astype(int)
