import pandas as pd
import json

df = pd.read_excel('Distribucion de intervenciones Mecenazgo por Municipio, Provincias, Regiones y Macro regiones.xls')

# Metadata from rows 0 and 1
pob_tipo = {1: 1800.0, 2: 3700.0, 3: 7200.0, 4: 15000.0}
inv_tipo = {1: 600000.0, 2: 1200000.0, 3: 2400000.0, 4: 3600000.0}

# Data rows (skip metadata 0-1, skip summary 204-206)
data = df.iloc[2:204].copy()

col_nombre = data.columns[0]
col_macro = data.columns[1]
col_region = data.columns[2]
col_provincia = data.columns[3]
col_poblacion = data.columns[4]
col_area = data.columns[5]
col_densidad = data.columns[6]
col_t1 = data.columns[7]
col_t2 = data.columns[8]
col_t3 = data.columns[9]
col_t4 = data.columns[10]
col_totales = data.columns[11]

# Fill NaN with 0 for intervention columns
for col in [col_t1, col_t2, col_t3, col_t4, col_totales]:
    data[col] = data[col].fillna(0)

# =====================================================================
# LEVEL 1 - MUNICIPAL (Tipo 1): all rows where Tipo 1 > 0
# =====================================================================
municipal = data[data[col_t1] > 0].copy()
municipal_records = []
for _, r in municipal.iterrows():
    nombre = str(r[col_nombre]).replace(' (Minicipio)', '').replace(' (Municipio)', '').strip()
    macro = str(r[col_macro]).replace(' (Macro region)', '').replace(' (Macro Region)', '').strip()
    count = int(r[col_t1])
    pob = r[col_poblacion]
    area = r[col_area]
    dens = r[col_densidad]
    municipal_records.append({
        'nombre': nombre,
        'macro_region': macro,
        'region': str(r[col_region]),
        'provincia': str(r[col_provincia]),
        'poblacion': int(pob) if pd.notna(pob) else 0,
        'area_km2': round(float(area), 2) if pd.notna(area) else 0,
        'densidad': round(float(dens), 2) if pd.notna(dens) else 0,
        'intervenciones': count,
        'monto': count * inv_tipo[1],
        'pob_alcanzada': count * pob_tipo[1],
    })

# =====================================================================
# LEVEL 2 - PROVINCIAL (Tipo 2): all rows where Tipo 2 > 0
# =====================================================================
provincial = data[data[col_t2] > 0].copy()
provincial_records = []
for _, r in provincial.iterrows():
    nombre = str(r[col_nombre]).replace(' (Provincia)', '').replace(' (Minicipio)', '').strip()
    macro = str(r[col_macro]).replace(' (Macro region)', '').replace(' (Macro Region)', '').strip()
    count = int(r[col_t2])
    pob = r[col_poblacion]
    provincial_records.append({
        'nombre': nombre,
        'macro_region': macro,
        'region': str(r[col_region]),
        'provincia': str(r[col_provincia]),
        'poblacion': int(pob) if pd.notna(pob) else 0,
        'intervenciones': count,
        'monto': count * inv_tipo[2],
        'pob_alcanzada': count * pob_tipo[2],
    })

# =====================================================================
# LEVEL 3 - REGIONAL (Tipo 3): all rows where Tipo 3 > 0
# =====================================================================
regional = data[data[col_t3] > 0].copy()
regional_records = []
for _, r in regional.iterrows():
    nombre = str(r[col_nombre]).replace(' (Region)', '').strip()
    macro = str(r[col_macro]).replace(' (Macro region)', '').replace(' (Macro Region)', '').strip()
    count = int(r[col_t3])
    pob = r[col_poblacion]
    regional_records.append({
        'nombre': nombre,
        'macro_region': macro,
        'region': str(r[col_region]),
        'poblacion': int(pob) if pd.notna(pob) else 0,
        'intervenciones': count,
        'monto': count * inv_tipo[3],
        'pob_alcanzada': count * pob_tipo[3],
    })

# =====================================================================
# LEVEL 4 - MACRO-REGIONAL (Tipo 4): all rows where Tipo 4 > 0
# =====================================================================
macro_reg = data[data[col_t4] > 0].copy()
macro_records = []
for _, r in macro_reg.iterrows():
    nombre = str(r[col_nombre]).replace(' (Macro region)', '').replace(' (Macro Region)', '').strip()
    macro = str(r[col_macro]).replace(' (Macro region)', '').replace(' (Macro Region)', '').strip()
    count = int(r[col_t4])
    pob = r[col_poblacion]
    macro_records.append({
        'nombre': nombre,
        'macro_region': macro,
        'poblacion': int(pob) if pd.notna(pob) else 0,
        'intervenciones': count,
        'monto': count * inv_tipo[4],
        'pob_alcanzada': count * pob_tipo[4],
    })

# =====================================================================
# VERIFICATION
# =====================================================================
total_int = (sum(r['intervenciones'] for r in municipal_records) +
             sum(r['intervenciones'] for r in provincial_records) +
             sum(r['intervenciones'] for r in regional_records) +
             sum(r['intervenciones'] for r in macro_records))
total_monto = (sum(r['monto'] for r in municipal_records) +
               sum(r['monto'] for r in provincial_records) +
               sum(r['monto'] for r in regional_records) +
               sum(r['monto'] for r in macro_records))
total_pob = (sum(r['pob_alcanzada'] for r in municipal_records) +
             sum(r['pob_alcanzada'] for r in provincial_records) +
             sum(r['pob_alcanzada'] for r in regional_records) +
             sum(r['pob_alcanzada'] for r in macro_records))

print(f"=== VERIFICACION ===")
print(f"Municipal (Tipo 1): {len(municipal_records)} entidades, {sum(r['intervenciones'] for r in municipal_records)} intervenciones")
print(f"Provincial (Tipo 2): {len(provincial_records)} entidades, {sum(r['intervenciones'] for r in provincial_records)} intervenciones")
print(f"Regional (Tipo 3): {len(regional_records)} entidades, {sum(r['intervenciones'] for r in regional_records)} intervenciones")
print(f"Macro-Regional (Tipo 4): {len(macro_records)} entidades, {sum(r['intervenciones'] for r in macro_records)} intervenciones")
print(f"")
print(f"TOTAL intervenciones: {total_int} (esperado: 420)")
print(f"TOTAL monto: RD${total_monto:,.0f} (esperado: 446,400,000)")
print(f"TOTAL poblacion alcanzada: {total_pob:,.0f} (esperado: 1,401,600)")

# =====================================================================
# PROVINCE SUMMARY (aggregating municipal Tipo 1 by province)
# =====================================================================
prov_summary = {}
for m in municipal_records:
    prov = m['provincia']
    if prov not in prov_summary:
        prov_summary[prov] = {
            'provincia': prov,
            'macro_region': m['macro_region'],
            'region': m['region'],
            'num_municipios': 0,
            'intervenciones_t1': 0,
            'monto_t1': 0,
            'pob_alcanzada_t1': 0,
            'intervenciones_t2': 0,
            'monto_t2': 0,
            'pob_alcanzada_t2': 0,
        }
    prov_summary[prov]['num_municipios'] += 1
    prov_summary[prov]['intervenciones_t1'] += m['intervenciones']
    prov_summary[prov]['monto_t1'] += m['monto']
    prov_summary[prov]['pob_alcanzada_t1'] += m['pob_alcanzada']

# Add Tipo 2 provincial data
for p in provincial_records:
    prov = p['provincia']
    if prov not in prov_summary:
        prov_summary[prov] = {
            'provincia': prov,
            'macro_region': p['macro_region'],
            'region': p.get('region', ''),
            'num_municipios': 0,
            'intervenciones_t1': 0,
            'monto_t1': 0,
            'pob_alcanzada_t1': 0,
            'intervenciones_t2': 0,
            'monto_t2': 0,
            'pob_alcanzada_t2': 0,
        }
    prov_summary[prov]['intervenciones_t2'] += p['intervenciones']
    prov_summary[prov]['monto_t2'] += p['monto']
    prov_summary[prov]['pob_alcanzada_t2'] += p['pob_alcanzada']

prov_summary_list = sorted(prov_summary.values(), key=lambda x: x['provincia'])

# Add totals per province
for p in prov_summary_list:
    p['total_intervenciones'] = p['intervenciones_t1'] + p['intervenciones_t2']
    p['monto_total'] = p['monto_t1'] + p['monto_t2']
    p['pob_alcanzada_total'] = p['pob_alcanzada_t1'] + p['pob_alcanzada_t2']

# =====================================================================
# SAVE JSON FOR DASHBOARD
# =====================================================================
dashboard_data = {
    'metadata': {
        'pob_alcance_tipo': {str(k): v for k, v in pob_tipo.items()},
        'inversion_promedio_tipo': {str(k): v for k, v in inv_tipo.items()},
        'total_intervenciones': int(total_int),
        'total_inversion': total_monto,
        'total_poblacion_alcanzada': total_pob,
    },
    'municipal': municipal_records,
    'provincial': provincial_records,
    'regional': regional_records,
    'macro_regional': macro_records,
    'resumen_provincias': prov_summary_list,
}

with open('dashboard_data.json', 'w', encoding='utf-8') as f:
    json.dump(dashboard_data, f, ensure_ascii=False, indent=2)

# =====================================================================
# SAVE CSV FOR POWER BI
# =====================================================================
rows_csv = []
for m in municipal_records:
    rows_csv.append({
        'Entidad': m['nombre'], 'Nivel': 'Municipal', 'Tipo_Intervencion': 'Tipo 1',
        'Macro_Region': m['macro_region'], 'Region': m['region'], 'Provincia': m['provincia'],
        'Poblacion': m['poblacion'], 'Cantidad_Intervenciones': m['intervenciones'],
        'Inversion_Unitaria': inv_tipo[1], 'Monto_Total': m['monto'],
        'Pob_Alcanzada_Unitaria': pob_tipo[1], 'Pob_Alcanzada_Total': m['pob_alcanzada'],
    })
for p in provincial_records:
    rows_csv.append({
        'Entidad': p['nombre'], 'Nivel': 'Provincial', 'Tipo_Intervencion': 'Tipo 2',
        'Macro_Region': p['macro_region'], 'Region': p['region'], 'Provincia': p['provincia'],
        'Poblacion': p['poblacion'], 'Cantidad_Intervenciones': p['intervenciones'],
        'Inversion_Unitaria': inv_tipo[2], 'Monto_Total': p['monto'],
        'Pob_Alcanzada_Unitaria': pob_tipo[2], 'Pob_Alcanzada_Total': p['pob_alcanzada'],
    })
for r in regional_records:
    rows_csv.append({
        'Entidad': r['nombre'], 'Nivel': 'Regional', 'Tipo_Intervencion': 'Tipo 3',
        'Macro_Region': r['macro_region'], 'Region': r.get('region', ''), 'Provincia': '',
        'Poblacion': r['poblacion'], 'Cantidad_Intervenciones': r['intervenciones'],
        'Inversion_Unitaria': inv_tipo[3], 'Monto_Total': r['monto'],
        'Pob_Alcanzada_Unitaria': pob_tipo[3], 'Pob_Alcanzada_Total': r['pob_alcanzada'],
    })
for mr in macro_records:
    rows_csv.append({
        'Entidad': mr['nombre'], 'Nivel': 'Macro-Regional', 'Tipo_Intervencion': 'Tipo 4',
        'Macro_Region': mr['macro_region'], 'Region': '', 'Provincia': '',
        'Poblacion': mr['poblacion'], 'Cantidad_Intervenciones': mr['intervenciones'],
        'Inversion_Unitaria': inv_tipo[4], 'Monto_Total': mr['monto'],
        'Pob_Alcanzada_Unitaria': pob_tipo[4], 'Pob_Alcanzada_Total': mr['pob_alcanzada'],
    })

df_csv = pd.DataFrame(rows_csv)
df_csv.to_csv('datos_mecenazgo_powerbi.csv', index=False, encoding='utf-8-sig')
print(f"\nCSV Power BI: {len(df_csv)} filas")

print("\nListo!")
