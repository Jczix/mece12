import base64
from datetime import datetime

# Load logos
with open('logo-cultura.png', 'rb') as f:
    logo_cultura_b64 = base64.b64encode(f.read()).decode()
with open('logo-mecenazgo-desktop.svg', 'rb') as f:
    logo_mecenazgo_b64 = base64.b64encode(f.read()).decode()

fecha = "25 de febrero de 2026"

html = '''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Informe Ejecutivo - Solicitud de Inversión Plan de Escalamiento x10</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700&display=swap');
        * { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --rojo: #ed232a;
            --azul: #003876;
            --azul-light: #0a4a8a;
            --azul-dark: #002855;
            --gris-text: #3a4555;
            --gris-light: #e8ecf1;
        }
        body {
            font-family: 'Inter', 'Segoe UI', sans-serif;
            color: var(--gris-text);
            background: #f4f6f9;
            line-height: 1.7;
            -webkit-print-color-adjust: exact;
            print-color-adjust: exact;
        }
        .page {
            max-width: 850px;
            margin: 30px auto;
            background: white;
            box-shadow: 0 4px 30px rgba(0,0,0,0.1);
            border-radius: 4px;
            overflow: hidden;
        }

        /* HEADER OFICIAL */
        .header-oficial {
            background: linear-gradient(135deg, var(--azul-dark) 0%, var(--azul) 60%, var(--azul-light) 100%);
            padding: 24px 50px;
            display: flex;
            align-items: center;
            gap: 20px;
            border-bottom: 5px solid var(--rojo);
        }
        .header-oficial img.logo-cult { height: 58px; filter: brightness(0) invert(1); }
        .header-oficial img.logo-mece { height: 42px; filter: brightness(0) invert(1); }
        .header-oficial .hd { width: 2px; height: 45px; background: rgba(255,255,255,0.3); }
        .header-oficial .title-block h1 {
            color: white; font-size: 1.05em; font-weight: 700; line-height: 1.3;
        }
        .header-oficial .title-block .sub {
            color: rgba(255,255,255,0.65); font-size: 0.75em;
        }

        /* BODY */
        .body-content { padding: 40px 50px 30px; }

        /* DOCUMENT META */
        .doc-meta {
            display: flex; justify-content: space-between; align-items: flex-start;
            margin-bottom: 30px; padding-bottom: 20px; border-bottom: 2px solid var(--gris-light);
        }
        .doc-meta .left { font-size: 0.82em; color: var(--gris-text); line-height: 1.8; }
        .doc-meta .left strong { color: var(--azul); }
        .doc-meta .badge-conf {
            background: var(--rojo); color: white; font-size: 0.7em;
            padding: 5px 14px; border-radius: 20px; font-weight: 700;
            letter-spacing: 0.5px; text-transform: uppercase;
        }

        /* TITULOS */
        .doc-title {
            font-family: 'Merriweather', serif;
            font-size: 1.35em; font-weight: 700; color: var(--azul);
            margin-bottom: 8px; line-height: 1.4;
        }
        .doc-subtitle {
            font-size: 0.88em; color: var(--gris-text); margin-bottom: 28px;
            padding-bottom: 16px; border-bottom: 1px solid var(--gris-light);
        }

        h2 {
            font-size: 1em; color: var(--azul); font-weight: 700;
            margin: 28px 0 12px; padding-bottom: 6px;
            border-bottom: 2px solid var(--rojo); display: inline-block;
        }
        h2 .num {
            display: inline-block; background: var(--azul); color: white;
            width: 26px; height: 26px; border-radius: 50%; text-align: center;
            line-height: 26px; font-size: 0.85em; margin-right: 8px;
        }
        h3 {
            font-size: 0.9em; color: var(--azul-light); font-weight: 700;
            margin: 18px 0 8px;
        }

        p { font-size: 0.88em; margin-bottom: 12px; text-align: justify; }
        p.destacado {
            background: #f0f4ff; border-left: 4px solid var(--azul);
            padding: 14px 18px; border-radius: 0 8px 8px 0;
            font-weight: 500; margin: 16px 0;
        }
        p.alerta {
            background: #fff5f5; border-left: 4px solid var(--rojo);
            padding: 14px 18px; border-radius: 0 8px 8px 0;
            font-weight: 500; margin: 16px 0;
        }

        /* KPI HIGHLIGHT */
        .kpi-strip {
            display: grid; grid-template-columns: repeat(3, 1fr);
            gap: 12px; margin: 20px 0;
        }
        .kpi-box {
            background: linear-gradient(135deg, var(--azul-dark), var(--azul));
            color: white; border-radius: 10px; padding: 18px; text-align: center;
        }
        .kpi-box.green { background: linear-gradient(135deg, #00a86b, #00d084); }
        .kpi-box.red { background: linear-gradient(135deg, #c0392b, #ed232a); }
        .kpi-box .val { font-size: 2em; font-weight: 800; line-height: 1.1; }
        .kpi-box .lab { font-size: 0.72em; opacity: 0.85; margin-top: 4px; text-transform: uppercase; letter-spacing: 0.5px; }

        /* TABLES */
        table { width: 100%; border-collapse: collapse; margin: 14px 0 18px; font-size: 0.82em; }
        thead th {
            background: var(--azul); color: white; padding: 10px 12px;
            text-align: left; font-weight: 600; font-size: 0.9em;
        }
        thead th.num { text-align: right; }
        tbody td { padding: 9px 12px; border-bottom: 1px solid var(--gris-light); }
        tbody td.num { text-align: right; font-variant-numeric: tabular-nums; }
        tbody td.money { color: #00a86b; font-weight: 600; text-align: right; }
        tbody td.pop { color: var(--azul-light); font-weight: 600; text-align: right; }
        tbody tr:nth-child(even) { background: #fafbfc; }
        tbody tr:hover { background: #f0f4f8; }
        tfoot td {
            background: var(--azul); color: white; padding: 10px 12px;
            font-weight: 700;
        }
        tfoot td.num { text-align: right; }

        /* COMPARE TABLE */
        .compare-table { margin: 18px 0; }
        .compare-table td.arrow { text-align: center; color: var(--rojo); font-weight: 800; font-size: 1.2em; }
        .compare-table td.factor { text-align: center; font-weight: 800; }
        .compare-table td.factor.good { color: #00a86b; }
        .compare-table td.factor.great { color: var(--azul); }

        /* BULLET POINTS */
        ul { margin: 10px 0 14px 20px; font-size: 0.88em; }
        ul li { margin-bottom: 6px; }
        ul li strong { color: var(--azul); }

        ol { margin: 10px 0 14px 20px; font-size: 0.88em; }
        ol li { margin-bottom: 8px; }

        /* FIRMA */
        .firma-section {
            margin-top: 40px; padding-top: 30px;
            border-top: 2px solid var(--gris-light);
        }
        .firma-block {
            margin-top: 60px; width: 300px;
        }
        .firma-block .line { border-top: 2px solid var(--azul); padding-top: 6px; }
        .firma-block .name { font-weight: 700; color: var(--azul); font-size: 0.88em; }
        .firma-block .cargo { font-size: 0.78em; color: var(--gris-text); }

        /* FOOTER */
        .footer-doc {
            background: var(--azul-dark); color: rgba(255,255,255,0.7);
            padding: 14px 50px; font-size: 0.7em; text-align: center;
        }

        /* PRINT */
        @media print {
            body { background: white; }
            .page { box-shadow: none; margin: 0; max-width: none; border-radius: 0; }
            .body-content { padding: 30px 40px 20px; }
            @page { margin: 8mm; size: A4; }
        }
    </style>
</head>
<body>

<div class="page">

    <!-- HEADER OFICIAL -->
    <div class="header-oficial">
        <img src="data:image/png;base64,''' + logo_cultura_b64 + '''" class="logo-cult" alt="Ministerio de Cultura">
        <div class="hd"></div>
        <img src="data:image/svg+xml;base64,''' + logo_mecenazgo_b64 + '''" class="logo-mece" alt="Mecenazgo">
        <div class="hd"></div>
        <div class="title-block">
            <h1>Dirección General de Mecenazgo</h1>
            <div class="sub">Ministerio de Cultura &bull; República Dominicana</div>
        </div>
    </div>

    <div class="body-content">

        <!-- META -->
        <div class="doc-meta">
            <div class="left">
                <strong>Para:</strong> Ministro de Hacienda<br>
                <strong>De:</strong> Ministro de Cultura, en su condición de Presidente del Consejo de Mecenazgo<br>
                <strong>Fecha:</strong> ''' + fecha + '''
            </div>
            <div class="badge-conf">Informe Ejecutivo</div>
        </div>

        <!-- TITULO -->
        <div class="doc-title">Solicitud de Inversión para el Plan de Escalamiento x10 de Intervenciones Culturales 2026</div>
        <div class="doc-subtitle">Propuesta de asignación de <strong style="color:var(--rojo);">RD$446,400,000</strong> para la ejecución de 420 intervenciones culturales a nivel nacional, a través de gestores culturales en los cuatro niveles territoriales del país.</div>

        <!-- 1. RESUMEN EJECUTIVO -->
        <h2><span class="num">1</span>Resumen Ejecutivo</h2>
        <p>El Ministro de Cultura, en su condición de Presidente del Consejo de Mecenazgo, presenta ante el Ministerio de Hacienda esta solicitud de inversión por un monto de <strong>RD$446,400,000</strong> (cuatrocientos cuarenta y seis millones cuatrocientos mil pesos dominicanos) para ser asignados a la Dirección General de Mecenazgo y financiar el <strong>Plan de Escalamiento x10</strong> durante el año fiscal 2026.</p>
        <p>Este plan propone multiplicar por diez las intervenciones culturales ejecutadas en 2025, pasando de 42 a <strong>420 proyectos</strong> distribuidos estrategicamente en los cuatro niveles territoriales: municipal, provincial, regional y macro-regional. El objetivo es democratizar el acceso a la cultura en todo el territorio nacional, alcanzando a <strong>1,401,600 personas</strong>.</p>

        <p class="destacado"><strong>Hallazgo clave:</strong> Al multiplicar las intervenciones por 10, la inversión requerida solo se multiplica por 6.9 (no por 10), mientras que la cobertura poblacional se multiplica por 112. Esto demuestra que el modelo de escalamiento multi-nivel genera <strong>rendimientos crecientes a escala</strong>, haciendo esta inversión altamente eficiente.</p>

        <!-- KPI STRIP -->
        <div class="kpi-strip">
            <div class="kpi-box">
                <div class="val">420</div>
                <div class="lab">Intervenciones Planificadas</div>
            </div>
            <div class="kpi-box green">
                <div class="val">RD$446.4M</div>
                <div class="lab">Inversión Total Solicitada</div>
            </div>
            <div class="kpi-box red">
                <div class="val">1,401,600</div>
                <div class="lab">Personas Beneficiadas</div>
            </div>
        </div>

        <!-- 2. ANTECEDENTES -->
        <h2><span class="num">2</span>Antecedentes: Resultados 2025</h2>
        <p>Durante el año 2025, la Dirección General de Mecenazgo ejecutó un total de <strong>42 intervenciones</strong> culturales en diferentes territorios del país, con los siguientes resultados:</p>
        <ul>
            <li><strong>42 intervenciones</strong> en diferentes niveles y territorios del país</li>
            <li><strong>RD$65,000,000</strong> de inversión total canalizada a través del incentivo fiscal de mecenazgo</li>
            <li><strong>12,500 personas</strong> beneficiadas directamente por las intervenciones culturales</li>
            <li><strong>RD$1,547,619</strong> de inversión promedio por intervención</li>
            <li><strong>298 personas</strong> alcanzadas en promedio por cada proyecto</li>
        </ul>
        <p>Estos resultados, aunque positivos, revelan un potencial significativo de expansión. La experiencia adquirida en 2025 permitió identificar un modelo de escalamiento que optimiza la relación entre inversión y cobertura.</p>

        <!-- 3. PROPUESTA -->
        <h2><span class="num">3</span>Propuesta: Plan de Escalamiento x10</h2>
        <p>El Plan de Escalamiento x10 propone una estrategia de distribución territorial en cuatro niveles, cada uno con un alcance y monto diferenciado según su cobertura geográfica y poblacional:</p>

        <h3>3.1 Estructura de Intervenciones por Nivel</h3>
        <table>
            <thead>
                <tr>
                    <th>Nivel</th>
                    <th>Tipo</th>
                    <th class="num">Cantidad</th>
                    <th class="num">Inversión Unitaria</th>
                    <th class="num">Pob. por Interv.</th>
                    <th class="num">Inversión Total</th>
                    <th class="num">Pob. Total</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Municipal</td>
                    <td>Tipo 1</td>
                    <td class="num">240</td>
                    <td class="money">RD$600,000</td>
                    <td class="pop">1,800</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="pop">432,000</td>
                </tr>
                <tr>
                    <td>Provincial</td>
                    <td>Tipo 2</td>
                    <td class="num">120</td>
                    <td class="money">RD$1,200,000</td>
                    <td class="pop">3,700</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="pop">444,000</td>
                </tr>
                <tr>
                    <td>Regional</td>
                    <td>Tipo 3</td>
                    <td class="num">48</td>
                    <td class="money">RD$2,400,000</td>
                    <td class="pop">7,200</td>
                    <td class="money">RD$115,200,000</td>
                    <td class="pop">345,600</td>
                </tr>
                <tr>
                    <td>Macro-Regional</td>
                    <td>Tipo 4</td>
                    <td class="num">12</td>
                    <td class="money">RD$3,600,000</td>
                    <td class="pop">15,000</td>
                    <td class="money">RD$43,200,000</td>
                    <td class="pop">180,000</td>
                </tr>
            </tbody>
            <tfoot>
                <tr>
                    <td colspan="2"><strong>TOTAL</strong></td>
                    <td class="num">420</td>
                    <td class="num">&mdash;</td>
                    <td class="num">&mdash;</td>
                    <td class="num">RD$446,400,000</td>
                    <td class="num">1,401,600</td>
                </tr>
            </tfoot>
        </table>

        <p>La lógica de esta distribución es que los proyectos de mayor escala (regional y macro-regional) generan un efecto multiplicador en la cobertura poblacional, mientras que los proyectos municipales garantizan presencia territorial directa en las comunidades.</p>

        <h3>3.2 Distribución de la Inversión</h3>
        <table>
            <thead>
                <tr>
                    <th>Nivel</th>
                    <th class="num">Inversión</th>
                    <th class="num">% del Total</th>
                    <th class="num">Población</th>
                    <th class="num">% Población</th>
                    <th class="num">Costo / Persona</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Municipal (Tipo 1)</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="num">32.3%</td>
                    <td class="pop">432,000</td>
                    <td class="num">30.8%</td>
                    <td class="num">RD$333</td>
                </tr>
                <tr>
                    <td>Provincial (Tipo 2)</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="num">32.3%</td>
                    <td class="pop">444,000</td>
                    <td class="num">31.7%</td>
                    <td class="num">RD$324</td>
                </tr>
                <tr>
                    <td>Regional (Tipo 3)</td>
                    <td class="money">RD$115,200,000</td>
                    <td class="num">25.8%</td>
                    <td class="pop">345,600</td>
                    <td class="num">24.7%</td>
                    <td class="num">RD$333</td>
                </tr>
                <tr>
                    <td>Macro-Regional (Tipo 4)</td>
                    <td class="money">RD$43,200,000</td>
                    <td class="num">9.7%</td>
                    <td class="pop">180,000</td>
                    <td class="num">12.8%</td>
                    <td class="num">RD$240</td>
                </tr>
            </tbody>
            <tfoot>
                <tr>
                    <td><strong>TOTAL</strong></td>
                    <td class="num">RD$446,400,000</td>
                    <td class="num">100%</td>
                    <td class="num">1,401,600</td>
                    <td class="num">100%</td>
                    <td class="num">RD$318</td>
                </tr>
            </tfoot>
        </table>

        <!-- 4. ANALISIS COMPARATIVO -->
        <h2><span class="num">4</span>Análisis Comparativo: 2025 vs 2026</h2>
        <p>El siguiente análisis demuestra la eficiencia del modelo de escalamiento propuesto, comparando los indicadores clave de 2025 con las proyecciones de 2026:</p>

        <table class="compare-table">
            <thead>
                <tr>
                    <th>Indicador</th>
                    <th class="num">2025 (Real)</th>
                    <th style="text-align:center;">&#10132;</th>
                    <th class="num">2026 (Plan)</th>
                    <th style="text-align:center;">Factor</th>
                    <th>Interpretación</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Intervenciones</strong></td>
                    <td class="num">42</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>420</strong></td>
                    <td class="factor great">x10.0</td>
                    <td>Multiplicación exacta por 10</td>
                </tr>
                <tr>
                    <td><strong>Inversión Total</strong></td>
                    <td class="num">RD$65M</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>RD$446.4M</strong></td>
                    <td class="factor good">x6.9</td>
                    <td>Crece <strong>menos</strong> que las intervenciones</td>
                </tr>
                <tr>
                    <td><strong>Población Alcanzada</strong></td>
                    <td class="num">12,500</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>1,401,600</strong></td>
                    <td class="factor great">x112.1</td>
                    <td>Crece <strong>11 veces más</strong> que las intervenciones</td>
                </tr>
                <tr>
                    <td><strong>Inv. / Intervención</strong></td>
                    <td class="num">RD$1.55M</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>RD$1.06M</strong></td>
                    <td class="factor good">&minus;32%</td>
                    <td>Costo unitario se reduce un tercio</td>
                </tr>
                <tr>
                    <td><strong>Personas / Intervención</strong></td>
                    <td class="num">298</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>3,337</strong></td>
                    <td class="factor great">x11.2</td>
                    <td>Cada proyecto alcanza 11 veces más personas</td>
                </tr>
                <tr>
                    <td><strong>Costo / Persona</strong></td>
                    <td class="num">RD$5,200</td>
                    <td class="arrow">&#10132;</td>
                    <td class="num"><strong>RD$318</strong></td>
                    <td class="factor good">&minus;94%</td>
                    <td>El costo por beneficiario cae 16 veces</td>
                </tr>
            </tbody>
        </table>

        <p class="alerta"><strong>Dato crítico:</strong> Si se multiplicara la inversión linealmente por 10, el presupuesto requerido sería de RD$650,000,000. Sin embargo, el modelo multi-nivel propuesto logra los mismos 420 proyectos con solo <strong>RD$446,400,000</strong>, representando un <strong>ahorro de RD$203,600,000 (31.3%)</strong> frente al escalamiento lineal.</p>

        <!-- 5. ARGUMENTOS DE EFICIENCIA -->
        <h2><span class="num">5</span>Argumentos de Eficiencia de la Inversión</h2>

        <h3>5.1 Rendimientos Crecientes a Escala</h3>
        <p>El modelo de cuatro niveles territoriales genera eficiencias naturales:</p>
        <ul>
            <li><strong>Nivel municipal (57% de las intervenciones):</strong> 240 proyectos de RD$600,000 garantizan presencia directa en comunidades, alcanzando 1,800 personas cada uno. Estos proyectos son la base de la capilaridad territorial.</li>
            <li><strong>Nivel provincial (29% de las intervenciones):</strong> 120 proyectos de RD$1,200,000 duplican la inversión unitaria pero el alcance poblacional se duplica a 3,700 personas, manteniendo un costo por persona similar (RD$324).</li>
            <li><strong>Nivel regional (11% de las intervenciones):</strong> 48 proyectos de RD$2,400,000 cuadruplican la inversión unitaria respecto al municipal, pero alcanzan 4 veces más personas (7,200), manteniendo eficiencia.</li>
            <li><strong>Nivel macro-regional (3% de las intervenciones):</strong> 12 proyectos de RD$3,600,000 representan solo el 9.7% de la inversión pero alcanzan 15,000 personas cada uno, con el menor costo por persona (RD$240).</li>
        </ul>

        <h3>5.2 Eficiencia Comparada: Costo por Persona Beneficiada</h3>
        <p>El indicador más revelador de la eficiencia del plan es el <strong>costo por persona beneficiada</strong>:</p>
        <div class="kpi-strip">
            <div class="kpi-box">
                <div class="val">RD$5,200</div>
                <div class="lab">Costo/Persona 2025</div>
            </div>
            <div class="kpi-box red">
                <div class="val" style="font-size:1.5em;">&minus;94%</div>
                <div class="lab">Reducción</div>
            </div>
            <div class="kpi-box green">
                <div class="val">RD$318</div>
                <div class="lab">Costo/Persona 2026</div>
            </div>
        </div>
        <p>Esto significa que por cada peso invertido en 2026, se alcanza a <strong>16 veces más personas</strong> que en 2025. Esta reducción no implica una disminución en la calidad de las intervenciones, sino una optimización lograda por el efecto de escala de los proyectos regionales y macro-regionales.</p>

        <h3>5.3 Cobertura Territorial Nacional</h3>
        <p>El plan garantiza presencia en todo el territorio dominicano:</p>
        <ul>
            <li><strong>157 municipios</strong> con intervenciones directas de Tipo 1</li>
            <li><strong>32 provincias</strong> cubiertas con intervenciones de Tipo 2</li>
            <li><strong>10 regiones</strong> con proyectos de alcance regional (Tipo 3)</li>
            <li><strong>3 macro-regiones</strong> con intervenciones de alto impacto (Tipo 4)</li>
        </ul>
        <p>Esta distribución asegura que ningún territorio del país quede sin acceso a intervenciones culturales, cumpliendo con el mandato constitucional de garantizar el derecho a la cultura de todos los ciudadanos.</p>

        <!-- 6. IMPACTO ESPERADO -->
        <h2><span class="num">6</span>Impacto Esperado</h2>
        <p>La ejecución del Plan de Escalamiento x10 generará los siguientes impactos:</p>
        <ol>
            <li><strong>Democratización cultural:</strong> 1,401,600 dominicanos tendrán acceso directo a intervenciones culturales en sus comunidades, multiplicando por 112 la cobertura de 2025.</li>
            <li><strong>Activación económica local:</strong> Los RD$446.4 millones serán ejecutados por gestores culturales locales en todo el país, dinamizando las economías comunitarias y generando empleos directos e indirectos en el sector cultural.</li>
            <li><strong>Fortalecimiento del tejido social:</strong> Las intervenciones culturales a nivel municipal y provincial generan cohesión social, sentido de pertenencia e identidad cultural en las comunidades.</li>
            <li><strong>Descentralización efectiva:</strong> El 57% de las intervenciones (240) se ejecutan a nivel municipal, asegurando que los recursos lleguen directamente a las comunidades más alejadas de los centros urbanos.</li>
            <li><strong>Eficiencia fiscal demostrada:</strong> El costo por persona beneficiada de RD$318 posiciona al mecenazgo cultural como uno de los mecanismos de política pública de mayor retorno social por peso invertido.</li>
        </ol>

        <!-- 7. MECANISMO DE EJECUCION -->
        <h2><span class="num">7</span>Mecanismo de Ejecución</h2>
        <p>Los fondos serán canalizados a través del mecanismo de incentivo fiscal de mecenazgo establecido por ley, mediante el cual:</p>
        <ul>
            <li>Los <strong>gestores culturales acreditados</strong> en cada territorio serán responsables de la ejecución directa de los proyectos.</li>
            <li>La Dirección General de Mecenazgo supervisará la correcta ejecución, el cumplimiento de metas y la rendición de cuentas.</li>
            <li>Cada nivel de intervención cuenta con términos de referencia específicos, indicadores de resultado y mecanismos de seguimiento.</li>
            <li>Se realizarán informes trimestrales de ejecución y un informe final con medición de impacto.</li>
        </ul>

        <!-- 8. SOLICITUD FORMAL -->
        <h2><span class="num">8</span>Solicitud Formal</h2>
        <p>En virtud de lo expuesto, el Ministro de Cultura, en su condición de Presidente del Consejo de Mecenazgo, solicita respetuosamente al Ministerio de Hacienda:</p>

        <p class="destacado"><strong>La aprobación y asignación de RD$446,400,000 (cuatrocientos cuarenta y seis millones cuatrocientos mil pesos dominicanos)</strong> a la Dirección General de Mecenazgo para la ejecución del Plan de Escalamiento x10 de Intervenciones Culturales durante el año fiscal 2026, distribuidos de la siguiente manera:</p>

        <table>
            <thead>
                <tr>
                    <th>Concepto</th>
                    <th class="num">Monto</th>
                    <th class="num">% Total</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>240 Intervenciones Municipales (Tipo 1)</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="num">32.3%</td>
                </tr>
                <tr>
                    <td>120 Intervenciones Provinciales (Tipo 2)</td>
                    <td class="money">RD$144,000,000</td>
                    <td class="num">32.3%</td>
                </tr>
                <tr>
                    <td>48 Intervenciones Regionales (Tipo 3)</td>
                    <td class="money">RD$115,200,000</td>
                    <td class="num">25.8%</td>
                </tr>
                <tr>
                    <td>12 Intervenciones Macro-Regionales (Tipo 4)</td>
                    <td class="money">RD$43,200,000</td>
                    <td class="num">9.7%</td>
                </tr>
            </tbody>
            <tfoot>
                <tr>
                    <td><strong>TOTAL SOLICITADO</strong></td>
                    <td class="num">RD$446,400,000</td>
                    <td class="num">100%</td>
                </tr>
            </tfoot>
        </table>

        <p>Quedamos a disposición para ampliar cualquier aspecto de esta propuesta y presentar los detalles técnicos, territoriales y de ejecución que se requieran.</p>

        <!-- FIRMA -->
        <div class="firma-section">
            <p style="font-size:0.82em; color: var(--gris-text);">Atentamente,</p>
            <div class="firma-block">
                <div class="line">
                    <div class="name">Ministro de Cultura</div>
                    <div class="cargo">Presidente del Consejo de Mecenazgo</div>
                    <div class="cargo">República Dominicana</div>
                </div>
            </div>
        </div>

    </div>

    <!-- FOOTER -->
    <div class="footer-doc">
        Dirección General de Mecenazgo &bull; Ministerio de Cultura &bull; www.mecenazgo.gob.do
    </div>

</div>

</body>
</html>'''

with open('informe_ejecutivo.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Informe ejecutivo generado: {len(html):,} bytes")
print("Archivo: informe_ejecutivo.html")
