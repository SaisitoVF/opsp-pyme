import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO

st.set_page_config(
    page_title="OPSP-Pyme | Optimizador de Presupuestos",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "mostrar_inicio" not in st.session_state:
    st.session_state.mostrar_inicio = True
if "mostrar_tutorial" not in st.session_state:
    st.session_state.mostrar_tutorial = False
if "presets" not in st.session_state:
    st.session_state.presets = {
        "Caso de estudio (por defecto)": {
            "cf": 350000, "cv": 18000, "k": 25.0, "horas": 120,
            "devs": 2, "semanas": 6, "imprevistos": 20, "crecimiento": 5
        }
    }

# CSS profesional
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    .stApp { background: linear-gradient(160deg, #0b1120 0%, #111827 50%, #0f172a 100%); color: #e5e7eb; font-family: 'Inter', system-ui, sans-serif; }
    header[data-testid="stHeader"] { visibility: hidden; height: 0; }
    .main .block-container { padding-top: 0.5rem !important; }
    div[data-testid="stVerticalBlock"] > div:first-child { margin-top: 0 !important; }
    @keyframes fadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
    h1, h2, h3, h4 { font-family: 'Inter', sans-serif !important; font-weight: 600 !important; }
    [data-testid="stSidebar"] { background: #0f172a; border-right: 1px solid #1e293b; }
    div[data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.8);
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        transition: all 0.25s ease;
    }
    div[data-testid="stMetric"]:hover {
        border-color: #3b82f6;
        transform: translateY(-2px);
    }
    div[data-testid="stMetricValue"] {
        color: #60a5fa !important;
        font-weight: 700;
        font-size: 1.6rem;
    }
    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-size: 0.9rem;
    }
    .welcome-box {
        background: rgba(15, 23, 42, 0.9); border: 1px solid #1e293b; border-radius: 20px;
        padding: 2.8rem 2rem; text-align: center; box-shadow: 0 15px 35px rgba(0,0,0,0.35);
    }
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6, #2563eb); color: white; border: none;
        border-radius: 10px; padding: 0.65rem 1.6rem; font-weight: 500; transition: all 0.2s ease;
    }
    .stButton>button:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(59,130,246,0.4); }
</style>
""", unsafe_allow_html=True)

# Menú de inicio
if st.session_state.mostrar_inicio:
    st.markdown("""
    <div style="text-align: center; padding: 2rem 1rem 1rem 1rem;">
        <h1 style="font-size: 2.8rem; margin-bottom: 0.3rem;">📊 OPSP-Pyme</h1>
        <h3 style="font-weight: 400; color: #cbd5e1; margin-top: 0;">Optimizador de Presupuestos para Proyectos de Software en Pymes</h3>
        <br>
        <p><strong>Institución:</strong> INACAP &nbsp;·&nbsp; <strong>Carrera:</strong> Analista Programador</p>
        <p><strong>Asignatura:</strong> Funciones y Matrices</p>
        <br>
        <p><strong>Integrantes:</strong> Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel</p>
        <br>
        <p style="font-style: italic; color: #94a3b8;">Funciones cuadráticas · Sucesiones · Matrices de escenarios</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1.4, 1])
    with c2:
        if st.button("🚀 Iniciar aplicación", use_container_width=True, type="primary"):
            st.session_state.mostrar_inicio = False
            st.rerun()
        if st.button("📖 Ver guía rápida", use_container_width=True):
            st.session_state.mostrar_tutorial = True
            st.session_state.mostrar_inicio = False
            st.rerun()
    st.stop()

# Guía
if st.session_state.mostrar_tutorial:
    with st.expander("📖 Guía rápida de uso", expanded=True):
        st.markdown("""
        **Guía de OPSP-Pyme**

        - **Parámetros:** Modifique los valores en la barra lateral. Cada campo tiene una ayuda (tooltip) al pasar el mouse.
        - **Presets:** Puede guardar la configuración actual con un nombre y cargarla después.
        - **Escenarios:** Se calculan automáticamente cuatro escenarios realistas.
        - **Desvío:** En la pestaña de Escenarios verá la diferencia en pesos y porcentaje respecto al escenario Base.
        - **Ahorro de tiempo:** Estimación orientativa de horas administrativas liberadas (según el caso de estudio del proyecto).
        - **Exportar:** Descargue la matriz de escenarios en CSV desde la pestaña correspondiente.
        - **Sucesiones:** Elija entre aritmética o geométrica para la proyección acumulada.
        """)
        if st.button("Cerrar guía"):
            st.session_state.mostrar_tutorial = False
            st.rerun()

# App principal
st.markdown("# 📊 OPSP-Pyme")
st.markdown("##### Optimizador de Presupuestos · INACAP · Analista Programador")

colb1, colb2 = st.sidebar.columns(2)
with colb1:
    if st.button("🏠 Menú"):
        st.session_state.mostrar_inicio = True
        st.rerun()
with colb2:
    if st.button("📖 Guía"):
        st.session_state.mostrar_tutorial = True
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader("💾 Presets")
nombre_preset = st.sidebar.text_input("Nombre del preset", placeholder="Ej: Proyecto Stock 2026")
if st.sidebar.button("Guardar configuración actual"):
    if nombre_preset:
        st.session_state.presets[nombre_preset] = {
            "cf": st.session_state.get("cf_val", 350000),
            "cv": st.session_state.get("cv_val", 18000),
            "k": st.session_state.get("k_val", 25.0),
            "horas": st.session_state.get("horas_val", 120),
            "devs": st.session_state.get("devs_val", 2),
            "semanas": st.session_state.get("sem_val", 6),
            "imprevistos": st.session_state.get("imp_val", 20),
            "crecimiento": st.session_state.get("crec_val", 5)
        }
        st.sidebar.success(f"Preset '{nombre_preset}' guardado")
    else:
        st.sidebar.warning("Escriba un nombre")

preset_sel = st.sidebar.selectbox("Cargar preset", list(st.session_state.presets.keys()))
if st.sidebar.button("Cargar preset seleccionado"):
    p = st.session_state.presets[preset_sel]
    st.session_state.cf_val = p["cf"]
    st.session_state.cv_val = p["cv"]
    st.session_state.k_val = p["k"]
    st.session_state.horas_val = p["horas"]
    st.session_state.devs_val = p["devs"]
    st.session_state.sem_val = p["semanas"]
    st.session_state.imp_val = p["imprevistos"]
    st.session_state.crec_val = p["crecimiento"]
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.header("💱 Moneda")
moneda = st.sidebar.selectbox(
    "Seleccione la moneda",
    ["CLP", "USD", "EUR", "MXN", "ARS"],
    help="Elija la divisa en la que desea visualizar los costos. Se aplica un factor de conversión aproximado."
)

# Factores de conversión aproximados (desde CLP)
tasas = {
    "CLP": 1,
    "USD": 1 / 950,      # aprox. 1 USD ≈ 950 CLP
    "EUR": 1 / 1030,     # aprox. 1 EUR ≈ 1030 CLP
    "MXN": 1 / 50,       # aprox. 1 MXN ≈ 50 CLP
    "ARS": 1 / 1.1       # aproximado
}
simbolos = {
    "CLP": "$",
    "USD": "US$",
    "EUR": "€",
    "MXN": "MX$",
    "ARS": "AR$"
}
tasa = tasas[moneda]
simbolo = simbolos[moneda]

def formatear(valor):
    valor_conv = valor * tasa
    if moneda == "CLP":
        return f"{simbolo}{valor_conv:,.0f}"
    else:
        return f"{simbolo}{valor_conv:,.2f}"

cf = st.sidebar.number_input(f"Costos fijos (Cf) [{moneda}]", value=st.session_state.get("cf_val", 350000), step=10000, format="%d",
    key="cf_val", help="Costos fijos: nube, licencias, dominio, equipamiento. No dependen de las horas.")
cv = st.sidebar.number_input(f"Tarifa por hora (cv) [{moneda}]", value=st.session_state.get("cv_val", 18000), step=1000, format="%d",
    key="cv_val", help="Valor hora promedio del desarrollador o proveedor externo.")
k = st.sidebar.number_input("Factor de complejidad base (k)", value=st.session_state.get("k_val", 25.0), step=1.0, format="%.1f",
    key="k_val", help="Coeficiente base del término cuadrático. Representa complejidad y coordinación.")
horas_base = st.sidebar.number_input("Horas estimadas (base)", value=st.session_state.get("horas_val", 120), step=10,
    key="horas_val", help="Total de horas-hombre estimadas para el escenario esperado.")
num_desarrolladores = st.sidebar.number_input("Número de desarrolladores", value=st.session_state.get("devs_val", 2), min_value=1, step=1,
    key="devs_val", help="Número de personas. Aumenta el factor de coordinación (canales n(n-1)/2).")
semanas = st.sidebar.slider("Semanas / sprints", 4, 24, st.session_state.get("sem_val", 6),
    key="sem_val", help="Duración estimada del proyecto en periodos discretos.")
imprevistos_pct = st.sidebar.slider("Imprevistos (%)", 0, 50, st.session_state.get("imp_val", 20),
    key="imp_val", help="Porcentaje de contingencia. En Pymes suele estar entre 15% y 30%.")
crecimiento_semanal = st.sidebar.slider("Crecimiento semanal (%)", 0, 15, st.session_state.get("crec_val", 5),
    key="crec_val", help="Tasa de crecimiento del gasto semanal para la sucesión.")
tipo_sucesion = st.sidebar.radio("Tipo de sucesión", ["Aritmética", "Geométrica"],
    help="Aritmética: incremento constante. Geométrica: crecimiento porcentual.")

# Cálculos
factor_coordinacion = 1 + (num_desarrolladores * (num_desarrolladores - 1) / 20)
k_efectivo = k * factor_coordinacion

def calcular_costo(x, cf, cv, k_eff):
    return cf + cv * x + k_eff * (x ** 2)

escenarios = {
    "Optimista": {"factor_horas": 0.80, "imprevistos": imprevistos_pct * 0.5},
    "Base (Esperado)": {"factor_horas": 1.00, "imprevistos": imprevistos_pct},
    "Contingencia Moderada": {"factor_horas": 1.20, "imprevistos": imprevistos_pct * 1.2},
    "Pesimista / Alto Riesgo": {"factor_horas": 1.40, "imprevistos": imprevistos_pct * 1.5}
}

resultados = []
costo_base_ref = calcular_costo(horas_base, cf, cv, k_efectivo) * (1 + imprevistos_pct / 100)
for nombre, datos in escenarios.items():
    horas = horas_base * datos["factor_horas"]
    costo_sin_imp = calcular_costo(horas, cf, cv, k_efectivo)
    costo_total = costo_sin_imp * (1 + datos["imprevistos"] / 100)
    desvio = costo_total - costo_base_ref
    desvio_pct = (desvio / costo_base_ref * 100) if costo_base_ref else 0
    resultados.append({
        "Escenario": nombre,
        "Horas": round(horas),
        "Costo sin imprevistos": round(costo_sin_imp),
        "Imprevistos (%)": round(datos["imprevistos"], 1),
        "Costo Total": round(costo_total),
        "Desvío vs Base (CLP)": round(desvio),
        "Desvío (%)": round(desvio_pct, 1)
    })
df_escenarios = pd.DataFrame(resultados)

# Métricas
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric("Costo Base", formatear(calcular_costo(horas_base, cf, cv, k_efectivo)))
with m2:
    st.metric("Horas Base", horas_base)
with m3:
    st.metric("Desarrolladores", num_desarrolladores)
with m4:
    st.metric("k efectivo", f"{k_efectivo:.1f}")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Curva", "📊 Escenarios y Desvío", "📅 Proyección", "🔍 Desglose", "⏱️ Ahorro de Tiempo"])

with tab1:
    st.subheader("Curva de Costo Total vs. Esfuerzo")
    st.latex(r"C(x) = C_f + c_v \cdot x + k_{efectivo} \cdot x^2")
    x_range = np.linspace(max(20, horas_base * 0.4), horas_base * 1.9, 120)
    y_range = calcular_costo(x_range, cf, cv, k_efectivo)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x_range, y=y_range, mode='lines', name='C(x)', line=dict(color='#60a5fa', width=3)))
    colores = ['#34d399', '#60a5fa', '#fbbf24', '#f87171']
    for i, row in df_escenarios.iterrows():
        fig.add_trace(go.Scatter(x=[row["Horas"]], y=[calcular_costo(row["Horas"], cf, cv, k_efectivo)],
                                 mode='markers+text', name=row["Escenario"],
                                 marker=dict(size=13, color=colores[i]),
                                 text=[row["Escenario"]], textposition="top center"))
    fig.update_layout(template="plotly_dark", height=500, hovermode="x unified",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.35)")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Matriz de Escenarios y Desvío respecto al Base")
    figb = px.bar(df_escenarios, x="Escenario", y="Costo Total", color="Escenario",
                  color_discrete_sequence=colores, text="Costo Total")
    figb.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
    figb.update_layout(template="plotly_dark", height=480, showlegend=False,
                       paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.35)")
    st.plotly_chart(figb, use_container_width=True)
    st.dataframe(df_escenarios.style.format({
        "Costo sin imprevistos": lambda x: formatear(x),
        "Costo Total": lambda x: formatear(x),
        "Desvío vs Base (CLP)": lambda x: formatear(x)
    }), use_container_width=True, hide_index=True)
    st.caption("El desvío muestra cuánto más (o menos) cuesta cada escenario respecto al Base (Esperado).")

    # Exportar
    csv = df_escenarios.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Descargar matriz de escenarios (CSV)", csv, "OPSP_Pyme_Escenarios.csv", "text/csv")

with tab3:
    st.subheader(f"Proyección Acumulada · Sucesión {tipo_sucesion}")
    costo_semanal_base = calcular_costo(horas_base, cf, cv, k_efectivo) / semanas
    figa = go.Figure()
    for i, row in df_escenarios.iterrows():
        factor = row["Costo Total"] / max(1, calcular_costo(horas_base, cf, cv, k_efectivo))
        a1 = costo_semanal_base * factor
        sem = np.arange(1, semanas + 1)
        if tipo_sucesion == "Aritmética":
            d = a1 * (crecimiento_semanal / 100)
            costos = a1 + (sem - 1) * d
        else:
            r = 1 + (crecimiento_semanal / 100)
            costos = a1 * (r ** (sem - 1))
        figa.add_trace(go.Scatter(x=sem, y=np.cumsum(costos), mode='lines+markers',
                                  name=row["Escenario"], line=dict(color=colores[i], width=3)))
    figa.update_layout(template="plotly_dark", height=500, hovermode="x unified",
                       paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.35)",
                       xaxis_title="Semana", yaxis_title="Costo acumulado (CLP)")
    st.plotly_chart(figa, use_container_width=True)
    if tipo_sucesion == "Aritmética":
        st.latex(r"a_n = a_1 + (n-1)d \quad S_n = \frac{n}{2}(a_1 + a_n)")
    else:
        st.latex(r"a_n = a_1 \cdot r^{n-1} \quad S_n = a_1 \cdot \frac{r^n - 1}{r - 1}")

with tab4:
    st.subheader("Desglose del Costo Base")
    cf_v = cf
    lin = cv * horas_base
    cuad = k_efectivo * (horas_base ** 2)
    sin = calcular_costo(horas_base, cf, cv, k_efectivo)
    imp = sin * (imprevistos_pct / 100)
    tot = sin + imp
    desg = pd.DataFrame({
        "Componente": ["Costos fijos (Cf)", "Término lineal (cv·x)", "Término cuadrático (k_eff·x²)",
                       "Subtotal", f"Imprevistos ({imprevistos_pct}%)", "Costo Total"],
        "Valor (CLP)": [cf_v, lin, cuad, sin, imp, tot]
    })
    st.dataframe(desg.style.format({"Valor (CLP)": lambda x: formatear(x)}), use_container_width=True, hide_index=True)
    st.info(f"Con {num_desarrolladores} desarrollador(es), k efectivo = {k_efectivo:.1f} (factor de coordinación {factor_coordinacion:.2f}).")

with tab5:
    st.subheader("Estimación de Ahorro de Tiempo Operativo")
    st.markdown("""
    Según el caso de estudio del proyecto, una Pyme que registra stock y ventas manualmente dedica entre **8 y 15 horas semanales** a digitación y revisión.  
    Al automatizar, se estima una reducción del **70% al 80%**, liberando entre **6 y 12 horas semanales**.
    """)
    horas_manuales = st.slider("Horas semanales actuales en registro manual", 5, 25, 12)
    reduccion = st.slider("Porcentaje de reducción estimado (%)", 50, 90, 75)
    horas_liberadas = horas_manuales * (reduccion / 100)
    st.metric("Horas liberadas por semana", f"{horas_liberadas:.1f} h")
    st.metric("Horas liberadas al mes (aprox.)", f"{horas_liberadas * 4:.0f} h")
    st.caption("Esta estimación apoya la justificación de invertir en el software (Pregunta 3 del proyecto).")

st.markdown("---")
st.caption("OPSP-Pyme · INACAP · Analista Programador · Funciones y Matrices")
