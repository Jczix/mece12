import json
import base64

# Load data
with open('dashboard_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Load logos as base64 for embedding
with open('logo-cultura.png', 'rb') as f:
    logo_cultura_b64 = base64.b64encode(f.read()).decode()

with open('logo-mecenazgo-desktop.svg', 'rb') as f:
    logo_mecenazgo_b64 = base64.b64encode(f.read()).decode()

json_str = json.dumps(data, ensure_ascii=False)

html = '''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mecenazgo - Plan de Escalamiento x10 | 2025 vs 2026</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-datalabels@2.2.0/dist/chartjs-plugin-datalabels.min.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        * { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --rojo: #ed232a;
            --azul: #003876;
            --azul-light: #0a4a8a;
            --azul-dark: #002855;
            --blanco: #ffffff;
            --gris-bg: #f4f6f9;
            --gris-light: #e8ecf1;
            --gris-text: #5a6678;
            --verde: #00d084;
            --cyan: #0693e3;
            --naranja: #e67e22;
            --morado: #9b51e0;
        }
        body {
            font-family: 'Inter', 'Segoe UI', sans-serif;
            background: var(--gris-bg);
            color: #2c3e50;
            min-height: 100vh;
            -webkit-print-color-adjust: exact;
            print-color-adjust: exact;
        }

        /* HEADER */
        .header {
            background: linear-gradient(135deg, var(--azul-dark) 0%, var(--azul) 60%, var(--azul-light) 100%);
            padding: 16px 30px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 15px;
            flex-wrap: wrap;
            border-bottom: 4px solid var(--rojo);
        }
        .header-left {
            display: flex;
            align-items: center;
            gap: 18px;
        }
        .header-logo {
            height: 55px;
            filter: brightness(0) invert(1);
        }
        .header-divider {
            width: 2px;
            height: 45px;
            background: rgba(255,255,255,0.3);
        }
        .header h1 {
            font-size: 1.3em;
            color: var(--blanco);
            font-weight: 700;
            line-height: 1.2;
        }
        .header .subtitle {
            color: rgba(255,255,255,0.7);
            font-size: 0.8em;
            margin-top: 2px;
        }
        .header-right {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .header-badge {
            background: var(--rojo);
            color: white;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.75em;
            font-weight: 700;
            letter-spacing: 0.5px;
        }

        /* SECTION TITLES */
        .section-title {
            padding: 18px 30px 10px;
            font-size: 1.1em;
            font-weight: 700;
            color: var(--azul);
            border-bottom: 2px solid var(--rojo);
            margin: 0 30px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .section-title .st-line {
            flex: 1;
            height: 2px;
            background: var(--gris-light);
        }

        /* COMPARATIVE SECTION */
        .compare-section {
            padding: 20px 30px;
        }
        .compare-grid {
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            gap: 0;
            align-items: stretch;
        }
        .compare-card {
            background: white;
            border-radius: 14px;
            padding: 24px;
            border: 2px solid var(--gris-light);
            box-shadow: 0 2px 12px rgba(0,0,0,0.06);
        }
        .compare-card.left { border-left: 5px solid var(--gris-text); }
        .compare-card.right { border-left: 5px solid var(--rojo); }
        .compare-card h3 {
            font-size: 0.85em;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .compare-card.left h3 { color: var(--gris-text); }
        .compare-card.right h3 { color: var(--rojo); }
        .compare-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 0;
            border-bottom: 1px solid var(--gris-light);
        }
        .compare-row:last-child { border-bottom: none; }
        .compare-label { font-size: 0.82em; color: var(--gris-text); }
        .compare-value { font-size: 1.4em; font-weight: 800; }
        .compare-card.left .compare-value { color: var(--azul); }
        .compare-card.right .compare-value { color: var(--rojo); }

        .compare-arrow {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 20px 25px;
        }
        .arrow-icon {
            font-size: 2.5em;
            color: var(--rojo);
            font-weight: 800;
            line-height: 1;
        }
        .arrow-label {
            background: var(--azul);
            color: white;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.75em;
            font-weight: 700;
            white-space: nowrap;
            margin-top: 8px;
        }

        /* INSIGHT CARDS */
        .insights-row {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            padding: 0 30px 20px;
        }
        .insight-card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            border-left: 5px solid var(--azul);
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
            text-align: center;
        }
        .insight-card.green { border-left-color: var(--verde); }
        .insight-card.orange { border-left-color: var(--naranja); }
        .insight-card.red { border-left-color: var(--rojo); }
        .insight-multiplier {
            font-size: 2.5em;
            font-weight: 800;
            line-height: 1;
            margin-bottom: 6px;
        }
        .insight-card:nth-child(1) .insight-multiplier { color: var(--azul); }
        .insight-card.green .insight-multiplier { color: var(--verde); }
        .insight-card.orange .insight-multiplier { color: var(--naranja); }
        .insight-label { font-size: 0.78em; color: var(--gris-text); font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
        .insight-detail { font-size: 0.72em; color: var(--gris-text); margin-top: 4px; }

        /* KPI CARDS */
        .kpi-row {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
            gap: 12px;
            padding: 15px 30px;
        }
        .kpi-card {
            background: white;
            border-radius: 12px;
            padding: 16px;
            border-left: 4px solid var(--azul);
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        }
        .kpi-card.c1 { border-left-color: var(--cyan); }
        .kpi-card.c2 { border-left-color: var(--verde); }
        .kpi-card.c3 { border-left-color: var(--naranja); }
        .kpi-card.c4 { border-left-color: var(--morado); }
        .kpi-card.c5 { border-left-color: var(--rojo); }
        .kpi-card.c6 { border-left-color: var(--azul); }
        .kpi-label { font-size: 0.68em; color: var(--gris-text); text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px; font-weight: 600; }
        .kpi-value { font-size: 1.6em; font-weight: 800; color: var(--azul); }
        .kpi-detail { font-size: 0.68em; color: #95a5b5; margin-top: 3px; }

        /* LEVEL CARDS */
        .level-cards {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
            padding: 0 30px 16px;
        }
        .level-card {
            background: white;
            border-radius: 12px;
            padding: 14px;
            border: 2px solid var(--gris-light);
            cursor: pointer;
            transition: all 0.2s;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        }
        .level-card:hover { border-color: var(--azul); transform: translateY(-2px); box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        .level-card.active { border-color: var(--azul); background: var(--azul); }
        .level-card.active .lc-title, .level-card.active .lc-sub { color: rgba(255,255,255,0.8) !important; }
        .level-card.active .lc-value { color: white !important; }
        .lc-title { font-size: 0.68em; color: var(--gris-text); text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }
        .lc-value { font-size: 1.7em; font-weight: 800; margin: 4px 0; }
        .lc-sub { font-size: 0.68em; color: #95a5b5; }
        .level-card:nth-child(1) .lc-value { color: var(--azul); }
        .level-card:nth-child(2) .lc-value { color: var(--cyan); }
        .level-card:nth-child(3) .lc-value { color: var(--verde); }
        .level-card:nth-child(4) .lc-value { color: var(--naranja); }
        .level-card:nth-child(5) .lc-value { color: var(--morado); }

        /* FILTERS */
        .filters-section { padding: 0 30px 14px; }
        .filters-bar {
            background: white;
            border-radius: 12px;
            padding: 16px;
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            align-items: flex-end;
            border: 1px solid var(--gris-light);
            box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        }
        .filter-group { display: flex; flex-direction: column; gap: 4px; min-width: 160px; flex: 1; }
        .filter-group label { font-size: 0.68em; color: var(--gris-text); text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }
        .filter-group select, .filter-group input {
            background: var(--gris-bg);
            border: 1px solid var(--gris-light);
            color: #2c3e50;
            padding: 8px 10px;
            border-radius: 8px;
            font-size: 0.85em;
            outline: none;
            font-family: inherit;
        }
        .filter-group select:focus, .filter-group input:focus { border-color: var(--azul); }
        .btn { border: none; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-size: 0.85em; color: white; font-weight: 600; font-family: inherit; }
        .btn-clear { background: var(--rojo); }
        .btn-clear:hover { background: #d41f25; }
        .btn-export { background: var(--azul); }
        .btn-export:hover { background: var(--azul-dark); }

        /* CHARTS */
        .charts-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
            padding: 0 30px 16px;
            max-width: 1100px;
            margin-left: auto;
            margin-right: auto;
        }
        .chart-card {
            background: white;
            border-radius: 12px;
            padding: 18px;
            border: 1px solid var(--gris-light);
            box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        }
        .chart-card h3 {
            color: var(--azul);
            font-size: 0.88em;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid var(--gris-light);
            font-weight: 700;
        }
        .chart-container { position: relative; height: 280px; }
        .chart-card.full-width { grid-column: 1 / -1; }
        .chart-card.full-width .chart-container { height: 360px; }

        /* TABLES */
        .table-section { padding: 0 30px 20px; }
        .table-card {
            background: white;
            border-radius: 12px;
            padding: 18px;
            border: 1px solid var(--gris-light);
            box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        }
        .table-card h3 {
            color: var(--azul);
            font-size: 0.88em;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid var(--gris-light);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .record-count { font-size: 0.8em; color: var(--gris-text); font-weight: normal; }
        .table-wrapper { overflow-x: auto; max-height: 480px; overflow-y: auto; }
        table { width: 100%; border-collapse: collapse; font-size: 0.8em; }
        thead th {
            background: var(--azul);
            color: white;
            padding: 10px 8px;
            text-align: left;
            font-weight: 600;
            position: sticky;
            top: 0;
            z-index: 10;
            cursor: pointer;
            user-select: none;
            white-space: nowrap;
            font-size: 0.85em;
        }
        thead th:hover { background: var(--azul-light); }
        tbody tr { border-bottom: 1px solid var(--gris-light); transition: background 0.15s; }
        tbody tr:hover { background: #f0f4f8; }
        tbody tr:nth-child(even) { background: #fafbfc; }
        tbody tr:nth-child(even):hover { background: #f0f4f8; }
        tbody td { padding: 8px; white-space: nowrap; }
        .num { text-align: right; font-variant-numeric: tabular-nums; }
        .money { color: var(--verde); font-weight: 600; }
        .pop { color: var(--cyan); font-weight: 600; }
        .badge { display: inline-block; padding: 3px 8px; border-radius: 4px; font-size: 0.78em; font-weight: 700; }
        .badge-t1 { background: rgba(6,147,227,0.12); color: var(--cyan); }
        .badge-t2 { background: rgba(0,208,132,0.12); color: var(--verde); }
        .badge-t3 { background: rgba(230,126,34,0.12); color: var(--naranja); }
        .badge-t4 { background: rgba(155,81,224,0.12); color: var(--morado); }

        .tab-nav { display: flex; gap: 0; padding: 0 30px; }
        .tab-btn {
            background: white;
            border: 1px solid var(--gris-light);
            border-bottom: none;
            color: var(--gris-text);
            padding: 10px 20px;
            cursor: pointer;
            font-size: 0.85em;
            border-radius: 8px 8px 0 0;
            font-weight: 600;
            font-family: inherit;
        }
        .tab-btn.active { background: var(--azul); color: white; border-color: var(--azul); }
        .tab-btn:hover:not(.active) { background: var(--gris-light); }

        .footer {
            text-align: center;
            padding: 18px 30px;
            color: var(--gris-text);
            font-size: 0.75em;
            border-top: 2px solid var(--gris-light);
            margin-top: 10px;
            background: white;
        }
        .footer a { color: var(--azul); text-decoration: none; }

        /* PRINT */
        @media print {
            body { background: white; font-size: 9pt; }
            .header { padding: 10px 20px; }
            .filters-section, .btn, .tab-nav { display: none !important; }
            .kpi-row, .level-cards, .charts-grid, .compare-section, .insights-row, .table-section { padding-left: 15px; padding-right: 15px; }
            .chart-card, .kpi-card, .compare-card, .insight-card, .table-card, .level-card { box-shadow: none; border: 1px solid #ddd; }
            .compare-grid { grid-template-columns: 1fr auto 1fr; }
            .table-wrapper { max-height: none; overflow: visible; }
            .section-title { margin: 0 15px; }
            @page { margin: 10mm; size: landscape; }
        }

        @media (max-width: 900px) {
            .level-cards { grid-template-columns: repeat(3, 1fr); }
            .charts-grid { grid-template-columns: 1fr; max-width: none; }
            .compare-grid { grid-template-columns: 1fr; }
            .compare-arrow { flex-direction: row; padding: 10px; }
            .insights-row { grid-template-columns: 1fr; }
        }
        @media (max-width: 600px) {
            .kpi-row { grid-template-columns: repeat(2, 1fr); padding: 12px; }
            .level-cards { grid-template-columns: repeat(2, 1fr); padding: 0 12px 12px; }
            .filters-bar { flex-direction: column; }
        }
    </style>
</head>
<body>

<!-- HEADER -->
<div class="header">
    <div class="header-left">
        <img src="data:image/png;base64,''' + logo_cultura_b64 + '''" class="header-logo" alt="Ministerio de Cultura" style="height:60px; filter:brightness(0) invert(1);">
        <div class="header-divider"></div>
        <img src="data:image/svg+xml;base64,''' + logo_mecenazgo_b64 + '''" alt="Mecenazgo" style="height:45px; filter:brightness(0) invert(1);">
        <div class="header-divider"></div>
        <div>
            <h1>Dirección General de Mecenazgo</h1>
            <div class="subtitle">Plan de Escalamiento de Intervenciones 2026</div>
        </div>
    </div>
    <div class="header-right">
        <span class="header-badge">2025 vs 2026</span>
        <span class="header-badge" style="background:var(--azul);">x10 Intervenciones</span>
    </div>
</div>

<!-- COMPARATIVE SECTION -->
<div class="section-title">
    Comparativo: Mecenazgo 2025 vs Plan 2026 (x10)
    <span class="st-line"></span>
</div>

<div class="compare-section">
    <div class="compare-grid">
        <!-- 2025 -->
        <div class="compare-card left">
            <h3>Mecenazgo 2025 (Real)</h3>
            <div class="compare-row">
                <div><span class="compare-label">Intervenciones</span><br><span style="font-size:0.68em;color:#95a5b5;">Proyectos culturales ejecutados en el territorio nacional a través del mecanismo de mecenazgo.</span></div>
                <span class="compare-value">42</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Inversión Total</span><br><span style="font-size:0.68em;color:#95a5b5;">Monto total de recursos canalizados a través del incentivo fiscal de mecenazgo para financiar proyectos culturales.</span></div>
                <span class="compare-value" style="font-size:1.2em;">RD$65M</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Población Alcanzada</span><br><span style="font-size:0.68em;color:#95a5b5;">Cantidad de personas beneficiadas directamente por las intervenciones culturales en sus comunidades.</span></div>
                <span class="compare-value">12,500</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Inversión / Intervención</span><br><span style="font-size:0.68em;color:#95a5b5;">Costo promedio por cada proyecto ejecutado. Indica la escala promedio de cada intervención.</span></div>
                <span class="compare-value" style="font-size:1em;">RD$1.55M</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Personas / Intervención</span><br><span style="font-size:0.68em;color:#95a5b5;">Promedio de beneficiarios por cada proyecto. Mide el alcance comunitario de cada intervención.</span></div>
                <span class="compare-value" style="font-size:1em;">298</span>
            </div>
        </div>
        <!-- Arrow -->
        <div class="compare-arrow">
            <div class="arrow-icon">&#10132;</div>
            <div class="arrow-label">ESCALAR x10</div>
        </div>
        <!-- 2026 -->
        <div class="compare-card right">
            <h3>Plan 2026 (Proyectado)</h3>
            <div class="compare-row">
                <div><span class="compare-label">Intervenciones</span><br><span style="font-size:0.68em;color:#95a5b5;">Distribuidas en 4 niveles: municipal (240), provincial (120), regional (48) y macro-regional (12).</span></div>
                <span class="compare-value">420</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Inversión Total</span><br><span style="font-size:0.68em;color:#95a5b5;">Solo x6.9 vs 2025. La diversificación por niveles permite mayor eficiencia en el uso de recursos.</span></div>
                <span class="compare-value" style="font-size:1.2em;">RD$446.4M</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Población Alcanzada</span><br><span style="font-size:0.68em;color:#95a5b5;">x112 vs 2025. Las intervenciones regionales y macro-regionales amplifican drásticamente la cobertura.</span></div>
                <span class="compare-value">1,401,600</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Inversión / Intervención</span><br><span style="font-size:0.68em;color:#95a5b5;">32% menor que 2025. Mayor cantidad de proyectos de menor costo individual.</span></div>
                <span class="compare-value" style="font-size:1em;">RD$1.06M</span>
            </div>
            <div class="compare-row">
                <div><span class="compare-label">Personas / Intervención</span><br><span style="font-size:0.68em;color:#95a5b5;">11x mayor que 2025. Los niveles regionales y macro-regionales alcanzan miles de personas por proyecto.</span></div>
                <span class="compare-value" style="font-size:1em;">3,337</span>
            </div>
        </div>
    </div>
</div>

<!-- INSIGHT CARDS -->
<div class="insights-row">
    <div class="insight-card">
        <div class="insight-multiplier">x10</div>
        <div class="insight-label">Intervenciones</div>
        <div class="insight-detail">De 42 a 420 proyectos culturales. Se mantiene la proporción exacta de escalamiento.</div>
    </div>
    <div class="insight-card green">
        <div class="insight-multiplier">x6.9</div>
        <div class="insight-label">Inversión</div>
        <div class="insight-detail">De RD$65M a RD$446.4M. La inversión crece menos que las intervenciones (31% de ahorro vs x10 lineal = RD$650M), gracias a la mezcla de proyectos de distintas escalas.</div>
    </div>
    <div class="insight-card orange">
        <div class="insight-multiplier">x112</div>
        <div class="insight-label">Cobertura Poblacional</div>
        <div class="insight-detail">De 12,500 a 1,401,600 personas. La cobertura se multiplica 11 veces más que las intervenciones, porque los proyectos regionales y macro-regionales impactan a miles de personas cada uno.</div>
    </div>
</div>

<div class="charts-grid" style="padding-top:0;">
    <div class="chart-card">
        <h3>Comparativo 2025 vs 2026</h3>
        <div class="chart-container"><canvas id="ch-compare"></canvas></div>
    </div>
    <div class="chart-card">
        <h3>Eficiencia: Costo por Persona Alcanzada</h3>
        <div class="chart-container"><canvas id="ch-eficiencia"></canvas></div>
    </div>
</div>

<!-- PLAN 2026 DETAIL SECTION -->
<div class="section-title" style="margin-top:5px;">
    Detalle del Plan 2026: Distribución por Nivel y Territorio
    <span class="st-line"></span>
</div>

<!-- KPIs Plan 2026 -->
<div class="kpi-row">
    <div class="kpi-card c1">
        <div class="kpi-label">Total Intervenciones</div>
        <div class="kpi-value" id="kpi-int">-</div>
        <div class="kpi-detail" id="kpi-int-d"></div>
    </div>
    <div class="kpi-card c2">
        <div class="kpi-label">Monto Total Invertido</div>
        <div class="kpi-value" id="kpi-monto" style="color:var(--verde);">-</div>
        <div class="kpi-detail" id="kpi-monto-d"></div>
    </div>
    <div class="kpi-card c3">
        <div class="kpi-label">Población Alcanzada</div>
        <div class="kpi-value" id="kpi-pob" style="color:var(--naranja);">-</div>
        <div class="kpi-detail" id="kpi-pob-d"></div>
    </div>
    <div class="kpi-card c4">
        <div class="kpi-label">Municipios</div>
        <div class="kpi-value" id="kpi-munis" style="color:var(--morado);">-</div>
        <div class="kpi-detail" id="kpi-munis-d"></div>
    </div>
    <div class="kpi-card c5">
        <div class="kpi-label">Provincias</div>
        <div class="kpi-value" id="kpi-provs" style="color:var(--rojo);">-</div>
        <div class="kpi-detail" id="kpi-provs-d"></div>
    </div>
    <div class="kpi-card c6">
        <div class="kpi-label">Inv. Promedio</div>
        <div class="kpi-value" id="kpi-prom">-</div>
        <div class="kpi-detail" id="kpi-prom-d"></div>
    </div>
</div>

<!-- Level Cards -->
<div class="level-cards">
    <div class="level-card active" onclick="selectLevel('all', this)">
        <div class="lc-title">Todos</div>
        <div class="lc-value" id="lc-all">420</div>
        <div class="lc-sub">intervenciones</div>
    </div>
    <div class="level-card" onclick="selectLevel('municipal', this)">
        <div class="lc-title">Municipal (T1)</div>
        <div class="lc-value" id="lc-t1">240</div>
        <div class="lc-sub">RD$600K | 1,800 pob</div>
    </div>
    <div class="level-card" onclick="selectLevel('provincial', this)">
        <div class="lc-title">Provincial (T2)</div>
        <div class="lc-value" id="lc-t2">120</div>
        <div class="lc-sub">RD$1.2M | 3,700 pob</div>
    </div>
    <div class="level-card" onclick="selectLevel('regional', this)">
        <div class="lc-title">Regional (T3)</div>
        <div class="lc-value" id="lc-t3">48</div>
        <div class="lc-sub">RD$2.4M | 7,200 pob</div>
    </div>
    <div class="level-card" onclick="selectLevel('macro', this)">
        <div class="lc-title">Macro-Reg (T4)</div>
        <div class="lc-value" id="lc-t4">12</div>
        <div class="lc-sub">RD$3.6M | 15,000 pob</div>
    </div>
</div>

<!-- Filters -->
<div class="filters-section">
    <div class="filters-bar">
        <div class="filter-group">
            <label>Macro Región</label>
            <select id="f-macro" onchange="applyFilters()"><option value="">Todas</option></select>
        </div>
        <div class="filter-group">
            <label>Región</label>
            <select id="f-region" onchange="applyFilters()"><option value="">Todas</option></select>
        </div>
        <div class="filter-group">
            <label>Provincia</label>
            <select id="f-prov" onchange="applyFilters()"><option value="">Todas</option></select>
        </div>
        <div class="filter-group">
            <label>Buscar</label>
            <input type="text" id="f-search" placeholder="Nombre..." oninput="applyFilters()">
        </div>
        <button class="btn btn-clear" onclick="clearFilters()">Limpiar</button>
        <button class="btn btn-export" onclick="exportCSV()">Exportar CSV</button>
    </div>
</div>

<!-- Charts -->
<div class="charts-grid">
    <div class="chart-card">
        <h3>Intervenciones por Nivel</h3>
        <div class="chart-container"><canvas id="ch-niveles"></canvas></div>
    </div>
    <div class="chart-card">
        <h3>Distribución de Inversión por Nivel</h3>
        <div class="chart-container"><canvas id="ch-inv-nivel"></canvas></div>
    </div>
    <div class="chart-card full-width">
        <h3 id="ch-prov-title">Monto Invertido por Provincia (Top 15)</h3>
        <div class="chart-container"><canvas id="ch-prov-monto"></canvas></div>
    </div>
    <div class="chart-card">
        <h3 id="ch-pob-title">Población Alcanzada por Provincia (Top 10)</h3>
        <div class="chart-container"><canvas id="ch-pob-prov"></canvas></div>
    </div>
    <div class="chart-card">
        <h3>Intervenciones por Macro Región</h3>
        <div class="chart-container"><canvas id="ch-macro"></canvas></div>
    </div>
</div>

<!-- Tabs + Tables -->
<div class="tab-nav">
    <button class="tab-btn active" onclick="switchTab(this,'tab-detail')">Detalle por Nivel</button>
    <button class="tab-btn" onclick="switchTab(this,'tab-prov')">Resumen por Provincia</button>
</div>
<div class="table-section" id="tab-detail">
    <div class="table-card">
        <h3><span id="detail-title">Detalle de Intervenciones</span><span class="record-count" id="detail-count"></span></h3>
        <div class="table-wrapper">
            <table><thead><tr>
                <th onclick="sortDetail('nombre')">Entidad</th>
                <th onclick="sortDetail('nivel')">Nivel</th>
                <th onclick="sortDetail('macro_region')">Macro Región</th>
                <th onclick="sortDetail('region')">Región</th>
                <th onclick="sortDetail('provincia')">Provincia</th>
                <th onclick="sortDetail('poblacion')">Población</th>
                <th onclick="sortDetail('intervenciones')">Int.</th>
                <th onclick="sortDetail('monto')">Monto</th>
                <th onclick="sortDetail('pob_alcanzada')">Pob. Alcanzada</th>
            </tr></thead><tbody id="detail-body"></tbody><tfoot id="detail-foot"></tfoot></table>
        </div>
    </div>
</div>
<div class="table-section" id="tab-prov" style="display:none;">
    <div class="table-card">
        <h3>Resumen por Provincia (Municipal + Provincial)<span class="record-count" id="prov-count"></span></h3>
        <div class="table-wrapper">
            <table><thead><tr>
                <th onclick="sortProv('provincia')">Provincia</th>
                <th onclick="sortProv('macro_region')">Macro Región</th>
                <th onclick="sortProv('region')">Región</th>
                <th onclick="sortProv('num_municipios')">Munis</th>
                <th onclick="sortProv('intervenciones_t1')">T1</th>
                <th onclick="sortProv('intervenciones_t2')">T2</th>
                <th onclick="sortProv('total_intervenciones')">Total</th>
                <th onclick="sortProv('monto_total')">Monto</th>
                <th onclick="sortProv('pob_alcanzada_total')">Pob. Alcanzada</th>
            </tr></thead><tbody id="prov-body"></tbody><tfoot id="prov-foot"></tfoot></table>
        </div>
    </div>
</div>

<div class="footer">
    <strong>Dirección General de Mecenazgo</strong> &bull; Ministerio de Cultura &bull; <a href="https://www.mecenazgo.gob.do">www.mecenazgo.gob.do</a> &bull; Plan de Escalamiento de Intervenciones 2026
</div>

<script>
const D = ''' + json_str + ''';

let currentLevel = 'all';
let detailSort = { field: 'provincia', dir: 'asc' };
let provSort = { field: 'provincia', dir: 'asc' };
let charts = {};

const fmtMoney = n => { if (n >= 1e9) return 'RD$'+(n/1e9).toFixed(2)+'B'; if (n >= 1e6) return 'RD$'+(n/1e6).toFixed(1)+'M'; if (n >= 1e3) return 'RD$'+(n/1e3).toFixed(0)+'K'; return 'RD$'+n.toLocaleString('es-DO'); };
const fmtFull = n => 'RD$'+n.toLocaleString('es-DO',{maximumFractionDigits:0});
const fmtNum = n => n.toLocaleString('es-DO');

const ALL = [];
D.municipal.forEach(r => ALL.push({...r, nivel:'Municipal', tipo:'Tipo 1', badge:'badge-t1'}));
D.provincial.forEach(r => ALL.push({...r, nivel:'Provincial', tipo:'Tipo 2', badge:'badge-t2'}));
D.regional.forEach(r => ALL.push({...r, nivel:'Regional', tipo:'Tipo 3', badge:'badge-t3', provincia:r.provincia||'', region:r.region||''}));
D.macro_regional.forEach(r => ALL.push({...r, nivel:'Macro-Regional', tipo:'Tipo 4', badge:'badge-t4', provincia:r.provincia||'', region:r.region||''}));

const CL = {bg:['rgba(6,147,227,0.7)','rgba(0,208,132,0.7)','rgba(230,126,34,0.7)','rgba(155,81,224,0.7)'], bd:['#0693e3','#00d084','#e67e22','#9b51e0']};

function getFiltered() {
    let r = [...ALL];
    if (currentLevel==='municipal') r=r.filter(x=>x.nivel==='Municipal');
    else if (currentLevel==='provincial') r=r.filter(x=>x.nivel==='Provincial');
    else if (currentLevel==='regional') r=r.filter(x=>x.nivel==='Regional');
    else if (currentLevel==='macro') r=r.filter(x=>x.nivel==='Macro-Regional');
    const m=document.getElementById('f-macro').value, rg=document.getElementById('f-region').value, p=document.getElementById('f-prov').value, s=document.getElementById('f-search').value.toLowerCase();
    if (m) r=r.filter(x=>x.macro_region===m);
    if (rg) r=r.filter(x=>x.region===rg);
    if (p) r=r.filter(x=>x.provincia===p);
    if (s) r=r.filter(x=>x.nombre.toLowerCase().includes(s)||(x.provincia||'').toLowerCase().includes(s));
    return r;
}
function getFilteredProvs() {
    let p=[...D.resumen_provincias];
    const m=document.getElementById('f-macro').value,rg=document.getElementById('f-region').value,pr=document.getElementById('f-prov').value,s=document.getElementById('f-search').value.toLowerCase();
    if(m)p=p.filter(x=>x.macro_region===m);if(rg)p=p.filter(x=>x.region===rg);if(pr)p=p.filter(x=>x.provincia===pr);if(s)p=p.filter(x=>x.provincia.toLowerCase().includes(s));
    return p;
}
function initFilters(){
    fillSel('f-macro',[...new Set(ALL.map(r=>r.macro_region).filter(Boolean))].sort());
    fillSel('f-region',[...new Set(ALL.map(r=>r.region).filter(Boolean))].sort());
    fillSel('f-prov',[...new Set(ALL.map(r=>r.provincia).filter(Boolean))].sort());
}
function fillSel(id,opts){const s=document.getElementById(id);const c=s.value;while(s.options.length>1)s.remove(1);opts.forEach(o=>{const op=document.createElement('option');op.value=o;op.textContent=o;s.appendChild(op);});s.value=c;}
function applyFilters(){
    let r=[...ALL];
    if(currentLevel==='municipal')r=r.filter(x=>x.nivel==='Municipal');else if(currentLevel==='provincial')r=r.filter(x=>x.nivel==='Provincial');else if(currentLevel==='regional')r=r.filter(x=>x.nivel==='Regional');else if(currentLevel==='macro')r=r.filter(x=>x.nivel==='Macro-Regional');
    const m=document.getElementById('f-macro').value;if(m)r=r.filter(x=>x.macro_region===m);
    fillSel('f-region',[...new Set(r.map(x=>x.region).filter(Boolean))].sort());
    const rg=document.getElementById('f-region').value;if(rg)r=r.filter(x=>x.region===rg);
    fillSel('f-prov',[...new Set(r.map(x=>x.provincia).filter(Boolean))].sort());
    updateAll();
}
function clearFilters(){
    document.getElementById('f-macro').value='';document.getElementById('f-region').value='';document.getElementById('f-prov').value='';document.getElementById('f-search').value='';
    currentLevel='all';document.querySelectorAll('.level-card').forEach(c=>c.classList.remove('active'));document.querySelectorAll('.level-card')[0].classList.add('active');
    initFilters();updateAll();
}
function selectLevel(l,el){currentLevel=l;document.querySelectorAll('.level-card').forEach(c=>c.classList.remove('active'));el.classList.add('active');applyFilters();}
function updateAll(){const r=getFiltered();updateKPIs(r);updateLevelCards();updateCharts(r);updateDetailTable(r);updateProvTable();}

function updateKPIs(r){
    const ti=r.reduce((s,x)=>s+x.intervenciones,0),tm=r.reduce((s,x)=>s+x.monto,0),tp=r.reduce((s,x)=>s+x.pob_alcanzada,0);
    const mu=new Set(r.filter(x=>x.nivel==='Municipal').map(x=>x.nombre)).size;
    const pr=new Set(r.filter(x=>x.provincia).map(x=>x.provincia)).size;
    const pm=ti>0?tm/ti:0;
    document.getElementById('kpi-int').textContent=fmtNum(ti);document.getElementById('kpi-int-d').textContent='de 420 total';
    document.getElementById('kpi-monto').textContent=fmtMoney(tm);document.getElementById('kpi-monto-d').textContent=fmtFull(tm);
    document.getElementById('kpi-pob').textContent=fmtNum(tp);document.getElementById('kpi-pob-d').textContent='personas';
    document.getElementById('kpi-munis').textContent=mu;document.getElementById('kpi-munis-d').textContent='con Tipo 1';
    document.getElementById('kpi-provs').textContent=pr;document.getElementById('kpi-provs-d').textContent='provincias';
    document.getElementById('kpi-prom').textContent=fmtMoney(pm);document.getElementById('kpi-prom-d').textContent='por intervención';
}
function updateLevelCards(){
    const m=document.getElementById('f-macro').value,rg=document.getElementById('f-region').value,p=document.getElementById('f-prov').value,s=document.getElementById('f-search').value.toLowerCase();
    let a=[...ALL];if(m)a=a.filter(x=>x.macro_region===m);if(rg)a=a.filter(x=>x.region===rg);if(p)a=a.filter(x=>x.provincia===p);if(s)a=a.filter(x=>x.nombre.toLowerCase().includes(s)||(x.provincia||'').toLowerCase().includes(s));
    const t1=a.filter(x=>x.nivel==='Municipal').reduce((s,x)=>s+x.intervenciones,0);
    const t2=a.filter(x=>x.nivel==='Provincial').reduce((s,x)=>s+x.intervenciones,0);
    const t3=a.filter(x=>x.nivel==='Regional').reduce((s,x)=>s+x.intervenciones,0);
    const t4=a.filter(x=>x.nivel==='Macro-Regional').reduce((s,x)=>s+x.intervenciones,0);
    document.getElementById('lc-all').textContent=t1+t2+t3+t4;document.getElementById('lc-t1').textContent=t1;document.getElementById('lc-t2').textContent=t2;document.getElementById('lc-t3').textContent=t3;document.getElementById('lc-t4').textContent=t4;
}

Chart.defaults.color='#5a6678';Chart.defaults.borderColor='rgba(0,0,0,0.06)';
Chart.register(ChartDataLabels);
Chart.defaults.set('plugins.datalabels',{display:false});
function dc(n){if(charts[n]){charts[n].destroy();charts[n]=null;}}

const DL_BAR={display:true,anchor:'end',align:'end',color:'#2c3e50',font:{weight:'bold',size:11},formatter:v=>v>=1e6?fmtMoney(v):v>=1000?fmtNum(v):v};
const DL_BAR_H={display:true,anchor:'end',align:'right',color:'#2c3e50',font:{weight:'bold',size:10},formatter:v=>v>=1e6?fmtMoney(v):fmtNum(v),clamp:true,clip:false};
const DL_PIE={display:true,color:'#fff',font:{weight:'bold',size:12},formatter:(v,ctx)=>{const t=ctx.chart.data.datasets[0].data.reduce((a,b)=>a+b,0);const p=t>0?Math.round(v/t*100):0;return v>0?v+'\\n('+p+'%)':'';},textAlign:'center'};

// COMPARATIVE CHARTS (static)
function initCompareCharts(){
    charts['compare']=new Chart(document.getElementById('ch-compare'),{
        type:'bar',
        data:{labels:['Intervenciones','Inversión (M RD$)','Pob. Alcanzada (K)'],
            datasets:[
                {label:'2025 (Real)',data:[42,65,12.5],backgroundColor:'rgba(0,56,118,0.7)',borderColor:'#003876',borderWidth:2,borderRadius:6},
                {label:'2026 (Proyectado)',data:[420,446.4,1401.6],backgroundColor:'rgba(237,35,42,0.7)',borderColor:'#ed232a',borderWidth:2,borderRadius:6}
            ]},
        options:{responsive:true,maintainAspectRatio:false,
            plugins:{legend:{position:'top',labels:{usePointStyle:true,font:{weight:'bold'}}},
                datalabels:{display:true,anchor:'end',align:'top',color:'#2c3e50',font:{weight:'bold',size:11},
                    formatter:(v,ctx)=>{const i=ctx.dataIndex;return i===0?v:i===1?v+'M':v+'K';}
                }
            },
            scales:{y:{beginAtZero:true},x:{ticks:{font:{size:11}}}}}
    });

    charts['eficiencia']=new Chart(document.getElementById('ch-eficiencia'),{
        type:'bar',
        data:{labels:['Costo/Persona (RD$)','Personas/Intervención','Costo/Intervención (M)'],
            datasets:[
                {label:'2025 (Real)',data:[5200, 298, 1.55],backgroundColor:'rgba(0,56,118,0.7)',borderColor:'#003876',borderWidth:2,borderRadius:6},
                {label:'2026 (Proyectado)',data:[318, 3337, 1.06],backgroundColor:'rgba(237,35,42,0.7)',borderColor:'#ed232a',borderWidth:2,borderRadius:6}
            ]},
        options:{responsive:true,maintainAspectRatio:false,
            plugins:{legend:{position:'top',labels:{usePointStyle:true,font:{weight:'bold'}}},
                datalabels:{display:true,anchor:'end',align:'top',color:'#2c3e50',font:{weight:'bold',size:11},
                    formatter:(v,ctx)=>{const i=ctx.dataIndex;return i===0?'RD$'+v.toLocaleString('es-DO'):i===1?v.toLocaleString('es-DO'):v+'M';}
                }
            },
            scales:{y:{beginAtZero:true},x:{ticks:{font:{size:10}}}}}
    });
}

function updateCharts(recs){
    dc('niveles');
    const bL={'Municipal':0,'Provincial':0,'Regional':0,'Macro-Regional':0};
    recs.forEach(r=>{if(bL[r.nivel]!==undefined)bL[r.nivel]+=r.intervenciones;});
    charts['niveles']=new Chart(document.getElementById('ch-niveles'),{type:'doughnut',
        data:{labels:['Municipal (T1)','Provincial (T2)','Regional (T3)','Macro-Reg (T4)'],datasets:[{data:Object.values(bL),backgroundColor:CL.bg,borderColor:CL.bd,borderWidth:2}]},
        options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{position:'bottom',labels:{padding:10,usePointStyle:true}},datalabels:DL_PIE}}
    });

    dc('invNivel');
    const iL={'Municipal':0,'Provincial':0,'Regional':0,'Macro-Regional':0};
    recs.forEach(r=>{if(iL[r.nivel]!==undefined)iL[r.nivel]+=r.monto;});
    charts['invNivel']=new Chart(document.getElementById('ch-inv-nivel'),{type:'bar',
        data:{labels:['Municipal','Provincial','Regional','Macro-Reg'],datasets:[{label:'Inversión',data:Object.values(iL),backgroundColor:CL.bg,borderColor:CL.bd,borderWidth:2,borderRadius:6}]},
        options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false},datalabels:{display:true,anchor:'end',align:'end',color:'#2c3e50',font:{weight:'bold',size:11},formatter:v=>fmtMoney(v)}},scales:{y:{beginAtZero:true,ticks:{callback:v=>fmtMoney(v)}}}}
    });

    dc('provMonto');
    const pm={};recs.filter(r=>r.provincia).forEach(r=>{pm[r.provincia]=(pm[r.provincia]||0)+r.monto;});
    const sp=Object.entries(pm).sort((a,b)=>b[1]-a[1]).slice(0,15);
    charts['provMonto']=new Chart(document.getElementById('ch-prov-monto'),{type:'bar',
        data:{labels:sp.map(s=>s[0]),datasets:[{label:'Monto',data:sp.map(s=>s[1]),backgroundColor:'rgba(0,56,118,0.5)',borderColor:'#003876',borderWidth:1,borderRadius:4}]},
        options:{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false},datalabels:DL_BAR_H},scales:{x:{beginAtZero:true,ticks:{callback:v=>fmtMoney(v)}}}}
    });

    dc('pobProv');
    const pp={};recs.filter(r=>r.provincia).forEach(r=>{pp[r.provincia]=(pp[r.provincia]||0)+r.pob_alcanzada;});
    const spp=Object.entries(pp).sort((a,b)=>b[1]-a[1]).slice(0,10);
    charts['pobProv']=new Chart(document.getElementById('ch-pob-prov'),{type:'bar',
        data:{labels:spp.map(s=>s[0]),datasets:[{label:'Población',data:spp.map(s=>s[1]),backgroundColor:'rgba(237,35,42,0.5)',borderColor:'#ed232a',borderWidth:1,borderRadius:4}]},
        options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false},datalabels:{display:true,anchor:'end',align:'end',color:'#2c3e50',font:{weight:'bold',size:10},formatter:v=>fmtNum(v)}},scales:{y:{beginAtZero:true,ticks:{callback:v=>fmtNum(v)}}}}
    });

    dc('macro');
    const mm={};recs.forEach(r=>{if(!mm[r.macro_region])mm[r.macro_region]={i:0,m:0,p:0};mm[r.macro_region].i+=r.intervenciones;mm[r.macro_region].m+=r.monto;mm[r.macro_region].p+=r.pob_alcanzada;});
    const ml=Object.keys(mm).sort();
    charts['macro']=new Chart(document.getElementById('ch-macro'),{type:'pie',
        data:{labels:ml,datasets:[{data:ml.map(l=>mm[l].i),backgroundColor:CL.bg.slice(0,ml.length),borderWidth:2}]},
        options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{position:'bottom',labels:{padding:10,usePointStyle:true}},datalabels:DL_PIE}}
    });
}

function updateDetailTable(recs){
    recs=[...recs];recs.sort((a,b)=>{let va=a[detailSort.field]||'',vb=b[detailSort.field]||'';if(typeof va==='string'){va=va.toLowerCase();vb=vb.toLowerCase();}return detailSort.dir==='asc'?(va<vb?-1:va>vb?1:0):(va>vb?-1:va<vb?1:0);});
    document.getElementById('detail-count').textContent=recs.length+' registros';
    const ll=currentLevel==='all'?'Todos los Niveles':currentLevel==='municipal'?'Municipal (Tipo 1)':currentLevel==='provincial'?'Provincial (Tipo 2)':currentLevel==='regional'?'Regional (Tipo 3)':'Macro-Regional (Tipo 4)';
    document.getElementById('detail-title').textContent='Detalle - '+ll;
    document.getElementById('detail-body').innerHTML=recs.map(r=>'<tr><td>'+r.nombre+'</td><td><span class="badge '+r.badge+'">'+r.nivel+'</span></td><td>'+r.macro_region+'</td><td>'+(r.region||'-')+'</td><td>'+(r.provincia||'-')+'</td><td class="num">'+fmtNum(r.poblacion)+'</td><td class="num"><strong>'+r.intervenciones+'</strong></td><td class="num money">'+fmtFull(r.monto)+'</td><td class="num pop">'+fmtNum(r.pob_alcanzada)+'</td></tr>').join('');
    const ti=recs.reduce((s,r)=>s+r.intervenciones,0),tm=recs.reduce((s,r)=>s+r.monto,0),tp=recs.reduce((s,r)=>s+r.pob_alcanzada,0);
    document.getElementById('detail-foot').innerHTML='<tr style="background:var(--azul);color:white;font-weight:700;"><td colspan="6">TOTALES</td><td class="num">'+fmtNum(ti)+'</td><td class="num">'+fmtFull(tm)+'</td><td class="num">'+fmtNum(tp)+'</td></tr>';
}
function sortDetail(f){detailSort=detailSort.field===f?{field:f,dir:detailSort.dir==='asc'?'desc':'asc'}:{field:f,dir:'asc'};updateDetailTable(getFiltered());}

function updateProvTable(){
    let provs=getFilteredProvs();provs=[...provs];provs.sort((a,b)=>{let va=a[provSort.field]||'',vb=b[provSort.field]||'';if(typeof va==='string'){va=va.toLowerCase();vb=vb.toLowerCase();}return provSort.dir==='asc'?(va<vb?-1:va>vb?1:0):(va>vb?-1:va<vb?1:0);});
    document.getElementById('prov-count').textContent=provs.length+' provincias';
    document.getElementById('prov-body').innerHTML=provs.map(p=>'<tr><td>'+p.provincia+'</td><td>'+p.macro_region+'</td><td>'+p.region+'</td><td class="num">'+p.num_municipios+'</td><td class="num"><span class="badge badge-t1">'+p.intervenciones_t1+'</span></td><td class="num"><span class="badge badge-t2">'+p.intervenciones_t2+'</span></td><td class="num"><strong>'+p.total_intervenciones+'</strong></td><td class="num money">'+fmtFull(p.monto_total)+'</td><td class="num pop">'+fmtNum(p.pob_alcanzada_total)+'</td></tr>').join('');
    const t={mu:0,t1:0,t2:0,tot:0,mo:0,po:0};provs.forEach(p=>{t.mu+=p.num_municipios;t.t1+=p.intervenciones_t1;t.t2+=p.intervenciones_t2;t.tot+=p.total_intervenciones;t.mo+=p.monto_total;t.po+=p.pob_alcanzada_total;});
    document.getElementById('prov-foot').innerHTML='<tr style="background:var(--azul);color:white;font-weight:700;"><td colspan="3">TOTALES</td><td class="num">'+t.mu+'</td><td class="num">'+t.t1+'</td><td class="num">'+t.t2+'</td><td class="num">'+t.tot+'</td><td class="num">'+fmtFull(t.mo)+'</td><td class="num">'+fmtNum(t.po)+'</td></tr>';
}
function sortProv(f){provSort=provSort.field===f?{field:f,dir:provSort.dir==='asc'?'desc':'asc'}:{field:f,dir:'asc'};updateProvTable();}

function switchTab(btn,id){document.querySelectorAll('.tab-btn').forEach(b=>b.classList.remove('active'));btn.classList.add('active');document.getElementById('tab-detail').style.display=id==='tab-detail'?'':'none';document.getElementById('tab-prov').style.display=id==='tab-prov'?'':'none';}

function exportCSV(){
    const recs=getFiltered();const h=['Entidad','Nivel','Macro Región','Región','Provincia','Población','Intervenciones','Monto','Pob. Alcanzada'];
    let csv='\\uFEFF'+h.join(',')+`\\n`;recs.forEach(r=>{csv+=['"'+r.nombre+'"',r.nivel,'"'+r.macro_region+'"','"'+(r.region||'')+'"','"'+(r.provincia||'')+'"',r.poblacion,r.intervenciones,r.monto,r.pob_alcanzada].join(',')+`\\n`;});
    const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8;'}));a.download='mecenazgo_2026.csv';a.click();
}

initFilters();
initCompareCharts();
updateAll();
</script>
</body>
</html>'''

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Dashboard generado: {len(html):,} bytes")
print("Con branding Mecenazgo (colores: #ed232a rojo, #003876 azul)")
print("Seccion comparativa 2025 vs 2026 incluida")
print("Print-friendly CSS incluido")
