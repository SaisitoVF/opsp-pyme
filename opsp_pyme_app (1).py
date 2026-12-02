import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

TRADUCCIONES = {
    "Español": {
        "titulo": "OPSP-Pyme", "subtitulo": "Optimizador de Presupuestos para Proyectos de Software en Pymes",
        "institucion": "Institución: INACAP · Carrera: Analista Programador",
        "asignatura": "Asignatura: Funciones y Matrices",
        "integrantes": "Integrantes: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Funciones cuadráticas · Sucesiones · Matrices de escenarios",
        "iniciar": "🚀 Iniciar aplicación", "guia": "📖 Ver guía rápida",
        "menu": "🏠 Menú", "guia_btn": "📖 Guía",
        "presets": "💾 Presets", "nombre_preset": "Nombre del preset",
        "guardar": "Guardar configuración actual", "cargar": "Cargar preset",
        "moneda": "💱 Moneda", "seleccione_moneda": "Seleccione la moneda",
        "parametros": "⚙️ Parámetros", "cf": "Costos fijos (Cf)", "cv": "Tarifa por hora (cv)",
        "k": "Factor de complejidad base (k)", "horas": "Horas estimadas (base)",
        "devs": "Número de desarrolladores", "semanas": "Semanas / sprints",
        "imprevistos": "Imprevistos (%)", "crecimiento": "Crecimiento semanal (%)",
        "sucesion": "Tipo de sucesión", "aritmetica": "Aritmética", "geometrica": "Geométrica",
        "costo_base": "Costo Base", "horas_base": "Horas Base", "desarrolladores": "Desarrolladores",
        "k_efectivo": "k efectivo", "tab_curva": "📈 Curva", "tab_escenarios": "📊 Escenarios y Desvío",
        "tab_proyeccion": "📅 Proyección", "tab_desglose": "🔍 Desglose", "tab_ahorro": "⏱️ Ahorro de Tiempo",
        "idioma": "🌐 Idioma"
    },
    "English": {
        "titulo": "OPSP-Pyme", "subtitulo": "Software Project Budget Optimizer for SMEs",
        "institucion": "Institution: INACAP · Career: Programming Analyst",
        "asignatura": "Subject: Functions and Matrices",
        "integrantes": "Team: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Quadratic functions · Sequences · Scenario matrices",
        "iniciar": "🚀 Start application", "guia": "📖 Quick guide",
        "menu": "🏠 Menu", "guia_btn": "📖 Guide",
        "presets": "💾 Presets", "nombre_preset": "Preset name",
        "guardar": "Save current configuration", "cargar": "Load preset",
        "moneda": "💱 Currency", "seleccione_moneda": "Select currency",
        "parametros": "⚙️ Parameters", "cf": "Fixed costs (Cf)", "cv": "Hourly rate (cv)",
        "k": "Base complexity factor (k)", "horas": "Estimated hours (base)",
        "devs": "Number of developers", "semanas": "Weeks / sprints",
        "imprevistos": "Contingency (%)", "crecimiento": "Weekly growth (%)",
        "sucesion": "Sequence type", "aritmetica": "Arithmetic", "geometrica": "Geometric",
        "costo_base": "Base Cost", "horas_base": "Base Hours", "desarrolladores": "Developers",
        "k_efectivo": "Effective k", "tab_curva": "📈 Curve", "tab_escenarios": "📊 Scenarios & Deviation",
        "tab_proyeccion": "📅 Projection", "tab_desglose": "🔍 Breakdown", "tab_ahorro": "⏱️ Time Savings",
        "idioma": "🌐 Language"
    },
    "中文": {"titulo": "OPSP-Pyme", "subtitulo": "中小企业软件项目预算优化器", "institucion": "机构：INACAP", "asignatura": "函数与矩阵", "integrantes": "团队成员", "modelo": "二次函数 · 数列 · 情景", "iniciar": "🚀 启动", "guia": "📖 指南", "menu": "🏠 菜单", "guia_btn": "📖 指南", "presets": "💾 预设", "nombre_preset": "名称", "guardar": "保存", "cargar": "加载", "moneda": "💱 货币", "seleccione_moneda": "选择货币", "parametros": "⚙️ 参数", "cf": "固定成本", "cv": "小时费率", "k": "复杂度因子", "horas": "预计小时", "devs": "开发人员", "semanas": "周数", "imprevistos": "意外 (%)", "crecimiento": "周增长 (%)", "sucesion": "数列类型", "aritmetica": "等差", "geometrica": "等比", "costo_base": "基准成本", "horas_base": "基准小时", "desarrolladores": "开发人员", "k_efectivo": "有效k", "tab_curva": "📈 曲线", "tab_escenarios": "📊 情景", "tab_proyeccion": "📅 预测", "tab_desglose": "🔍 明细", "tab_ahorro": "⏱️ 节省", "idioma": "🌐 语言"},
    "हिन्दी": {"titulo": "OPSP-Pyme", "subtitulo": "एसएमई बजट ऑप्टिमाइज़र", "institucion": "INACAP", "asignatura": "फलन और मैट्रिक्स", "integrantes": "टीम", "modelo": "द्विघात · अनुक्रम", "iniciar": "🚀 शुरू", "guia": "📖 गाइड", "menu": "🏠 मेनू", "guia_btn": "📖 गाइड", "presets": "💾 प्रीसेट", "nombre_preset": "नाम", "guardar": "सहेजें", "cargar": "लोड", "moneda": "💱 मुद्रा", "seleccione_moneda": "मुद्रा चुनें", "parametros": "⚙️ पैरामीटर", "cf": "निश्चित लागत", "cv": "प्रति घंटा", "k": "जटिलता", "horas": "घंटे", "devs": "डेवलपर्स", "semanas": "सप्ताह", "imprevistos": "आकस्मिक (%)", "crecimiento": "वृद्धि (%)", "sucesion": "अनुक्रम", "aritmetica": "अंकगणितीय", "geometrica": "ज्यामितीय", "costo_base": "लागत", "horas_base": "घंटे", "desarrolladores": "डेवलपर्स", "k_efectivo": "k", "tab_curva": "📈 वक्र", "tab_escenarios": "📊 परिदृश्य", "tab_proyeccion": "📅 प्रक्षेपण", "tab_desglose": "🔍 विवरण", "tab_ahorro": "⏱️ बचत", "idioma": "🌐 भाषा"},
    "العربية": {"titulo": "OPSP-Pyme", "subtitulo": "محسن الميزانية", "institucion": "INACAP", "asignatura": "الدوال", "integrantes": "الفريق", "modelo": "دوال تربيعية", "iniciar": "🚀 بدء", "guia": "📖 دليل", "menu": "🏠 قائمة", "guia_btn": "📖 دليل", "presets": "💾 إعدادات", "nombre_preset": "الاسم", "guardar": "حفظ", "cargar": "تحميل", "moneda": "💱 عملة", "seleccione_moneda": "اختر العملة", "parametros": "⚙️ معاملات", "cf": "تكاليف ثابتة", "cv": "سعر الساعة", "k": "عامل", "horas": "ساعات", "devs": "مطورون", "semanas": "أسابيع", "imprevistos": "طوارئ (%)", "crecimiento": "نمو (%)", "sucesion": "نوع", "aritmetica": "حسابية", "geometrica": "هندسية", "costo_base": "التكلفة", "horas_base": "ساعات", "desarrolladores": "مطورون", "k_efectivo": "k", "tab_curva": "📈 منحنى", "tab_escenarios": "📊 سيناريوهات", "tab_proyeccion": "📅 إسقاط", "tab_desglose": "🔍 تفصيل", "tab_ahorro": "⏱️ توفير", "idioma": "🌐 لغة"},
    "Français": {"titulo": "OPSP-Pyme", "subtitulo": "Optimiseur de budgets PME", "institucion": "INACAP", "asignatura": "Fonctions et Matrices", "integrantes": "Équipe", "modelo": "Fonctions quadratiques", "iniciar": "🚀 Démarrer", "guia": "📖 Guide", "menu": "🏠 Menu", "guia_btn": "📖 Guide", "presets": "💾 Préréglages", "nombre_preset": "Nom", "guardar": "Enregistrer", "cargar": "Charger", "moneda": "💱 Devise", "seleccione_moneda": "Sélectionner", "parametros": "⚙️ Paramètres", "cf": "Coûts fixes", "cv": "Tarif horaire", "k": "Facteur", "horas": "Heures", "devs": "Développeurs", "semanas": "Semaines", "imprevistos": "Imprévus (%)", "crecimiento": "Croissance (%)", "sucesion": "Type", "aritmetica": "Arithmétique", "geometrica": "Géométrique", "costo_base": "Coût base", "horas_base": "Heures", "desarrolladores": "Développeurs", "k_efectivo": "k", "tab_curva": "📈 Courbe", "tab_escenarios": "📊 Scénarios", "tab_proyeccion": "📅 Projection", "tab_desglose": "🔍 Détail", "tab_ahorro": "⏱️ Gain", "idioma": "🌐 Langue"},
    "বাংলা": {"titulo": "OPSP-Pyme", "subtitulo": "বাজেট অপটিমাইজার", "institucion": "INACAP", "asignatura": "ফাংশন", "integrantes": "টিম", "modelo": "দ্বিঘাত ফাংশন", "iniciar": "🚀 শুরু", "guia": "📖 গাইড", "menu": "🏠 মেনু", "guia_btn": "📖 গাইড", "presets": "💾 প্রিসেট", "nombre_preset": "নাম", "guardar": "সংরক্ষণ", "cargar": "লোড", "moneda": "💱 মুদ্রা", "seleccione_moneda": "নির্বাচন", "parametros": "⚙️ প্যারামিটার", "cf": "স্থির খরচ", "cv": "প্রতি ঘণ্টা", "k": "ফ্যাক্টর", "horas": "ঘণ্টা", "devs": "ডেভেলপার", "semanas": "সপ্তাহ", "imprevistos": "অপ্রত্যাশিত (%)", "crecimiento": "বৃদ্ধি (%)", "sucesion": "ধরন", "aritmetica": "গাণিতিক", "geometrica": "জ্যামিতিক", "costo_base": "খরচ", "horas_base": "ঘণ্টা", "desarrolladores": "ডেভেলপার", "k_efectivo": "k", "tab_curva": "📈 বক্র", "tab_escenarios": "📊 দৃশ্য", "tab_proyeccion": "📅 প্রক্ষেপ", "tab_desglose": "🔍 বিবরণ", "tab_ahorro": "⏱️ সাশ্রয়", "idioma": "🌐 ভাষা"},
    "Português": {"titulo": "OPSP-Pyme", "subtitulo": "Otimizador de Orçamentos PME", "institucion": "INACAP", "asignatura": "Funções e Matrizes", "integrantes": "Equipe", "modelo": "Funções quadráticas", "iniciar": "🚀 Iniciar", "guia": "📖 Guia", "menu": "🏠 Menu", "guia_btn": "📖 Guia", "presets": "💾 Predefinições", "nombre_preset": "Nome", "guardar": "Salvar", "cargar": "Carregar", "moneda": "💱 Moeda", "seleccione_moneda": "Selecionar", "parametros": "⚙️ Parâmetros", "cf": "Custos fixos", "cv": "Tarifa hora", "k": "Fator", "horas": "Horas", "devs": "Desenvolvedores", "semanas": "Semanas", "imprevistos": "Imprevistos (%)", "crecimiento": "Crescimento (%)", "sucesion": "Tipo", "aritmetica": "Aritmética", "geometrica": "Geométrica", "costo_base": "Custo base", "horas_base": "Horas", "desarrolladores": "Desenvolvedores", "k_efectivo": "k", "tab_curva": "📈 Curva", "tab_escenarios": "📊 Cenários", "tab_proyeccion": "📅 Projeção", "tab_desglose": "🔍 Detalhe", "tab_ahorro": "⏱️ Economia", "idioma": "🌐 Idioma"}
}

st.set_page_config(page_title="OPSP-Pyme", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

if "idioma" not in st.session_state: st.session_state.idioma = "Español"
if "mostrar_inicio" not in st.session_state: st.session_state.mostrar_inicio = True
if "mostrar_tutorial" not in st.session_state: st.session_state.mostrar_tutorial = False
if "presets" not in st.session_state:
    st.session_state.presets = {
        "Caso de estudio": {"cf": 350000, "cv": 18000, "k": 25.0, "horas": 120, "devs": 2, "semanas": 6, "imprevistos": 20, "crecimiento": 5}
    }

# Guía interactiva (ahora multiidioma)
if st.session_state.get("mostrar_tutorial", False):
    guia_textos = {
        "Español": """
        ### Bienvenido a la guía interactiva

        Esta herramienta estima y proyecta los costos de un proyecto de software usando un modelo matemático.

        **Paso 1 – Parámetros (barra lateral)**  
        - **Costos fijos (Cf):** Gastos que no dependen de las horas (nube, licencias, dominio).  
        - **Tarifa por hora (cv):** Valor hora del desarrollador.  
        - **Factor k:** Coeficiente del término cuadrático (complejidad y coordinación).  
        - **Horas estimadas:** Esfuerzo total del escenario base.  
        - **Número de desarrolladores:** Afecta el factor de coordinación y el costo.  
        - **Semanas / Imprevistos / Crecimiento:** Ajustan la proyección y los escenarios.

        **Paso 2 – Métricas superiores**  
        Muestran el costo base, horas, desarrolladores y el *k efectivo* actual.

        **Paso 3 – Pestañas**  
        - **Curva:** Visualiza la función \( C(x) = C_f + c_v x + k x^2 \).  
        - **Escenarios y Desvío:** Compara 4 escenarios y muestra la diferencia respecto al base.  
        - **Proyección:** Acumulado semana a semana (sucesión aritmética o geométrica).  
        - **Desglose:** Separa costos fijos, lineales, cuadráticos e imprevistos.  
        - **Ahorro de Tiempo:** Estima horas administrativas liberadas.

        **Paso 4 – Otras funciones**  
        - **Presets:** Guarde y cargue configuraciones.  
        - **Moneda:** Cambie la divisa de visualización.  
        - **Idioma:** Cambie el idioma de la interfaz.  
        - **Exportar:** Descargue la matriz de escenarios en CSV.
        """,
        "English": """
        ### Welcome to the interactive guide

        This tool estimates and projects software project costs using a mathematical model.

        **Step 1 – Parameters (sidebar)**  
        - **Fixed costs (Cf):** Expenses independent of hours.  
        - **Hourly rate (cv):** Developer hourly value.  
        - **Factor k:** Quadratic term coefficient.  
        - **Estimated hours:** Total effort for the base scenario.  
        - **Number of developers:** Affects coordination factor and cost.  
        - **Weeks / Contingency / Growth:** Adjust projection and scenarios.

        **Step 2 – Top metrics**  
        Show base cost, hours, developers and current effective *k*.

        **Step 3 – Tabs**  
        - **Curve:** Visualizes the cost function.  
        - **Scenarios & Deviation:** Compares 4 scenarios.  
        - **Projection:** Weekly accumulated cost.  
        - **Breakdown:** Separates fixed, linear and quadratic costs.  
        - **Time Savings:** Estimates freed administrative hours.

        **Step 4 – Other features**  
        Presets, currency, language and CSV export.
        """
    }
    texto_guia = guia_textos.get(st.session_state.idioma, guia_textos["Español"])
    with st.expander("📖 " + t.get("guia", "Guía"), expanded=True):
        st.markdown(texto_guia)
        if st.button("Cerrar" if st.session_state.idioma == "Español" else "Close"):
            st.session_state.mostrar_tutorial = False
            st.rerun()

t = TRADUCCIONES[st.session_state.idioma]

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    .stApp { background: linear-gradient(160deg, #0b1120 0%, #111827 50%, #0f172a 100%); color: #e5e7eb; font-family: 'Inter', sans-serif; }
    header[data-testid="stHeader"] { visibility: hidden; height: 0; }
    .main .block-container { padding-top: 0.5rem !important; }
    [data-testid="stSidebar"] { background: #0f172a; }
    div[data-testid="stMetric"] { background: rgba(30,41,59,0.8); border: 1px solid #334155; border-radius: 14px; padding: 1rem; }
    div[data-testid="stMetricValue"] { color: #60a5fa !important; font-weight: 700; }
    .stButton>button { background: linear-gradient(135deg,#3b82f6,#2563eb); color: white; border: none; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

st.sidebar.selectbox(t["idioma"], list(TRADUCCIONES.keys()), key="idioma")

# Botón de guía
if st.sidebar.button("📖 " + t.get("guia", "Guía"), key="btn_guia"):
    st.session_state.mostrar_tutorial = True
    st.rerun()

if st.session_state.mostrar_inicio:
    st.markdown(f"""
    <div style="text-align:center;padding:2rem 1rem;">
        <h1>📊 {t['titulo']}</h1>
        <h3 style="color:#cbd5e1;font-weight:400;">{t['subtitulo']}</h3>
        <p>{t['institucion']}</p><p>{t['asignatura']}</p>
        <p>{t['integrantes']}</p>
        <p style="color:#94a3b8;font-style:italic;">{t['modelo']}</p>
    </div>""", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1,1.4,1])
    with c2:
        if st.button(t["iniciar"], use_container_width=True, type="primary"):
            st.session_state.mostrar_inicio = False
            st.rerun()
    st.stop()

st.markdown(f"# 📊 {t['titulo']}")
st.markdown(f"##### {t['subtitulo']}")

if st.sidebar.button(t["menu"]):
    st.session_state.mostrar_inicio = True
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader(t["presets"])
nombre_preset = st.sidebar.text_input(t["nombre_preset"])
if st.sidebar.button(t["guardar"]) and nombre_preset:
    st.session_state.presets[nombre_preset] = {
        "cf": st.session_state.get("cf_val",350000), "cv": st.session_state.get("cv_val",18000),
        "k": st.session_state.get("k_val",25.0), "horas": st.session_state.get("horas_val",120),
        "devs": st.session_state.get("devs_val",2), "semanas": st.session_state.get("sem_val",6),
        "imprevistos": st.session_state.get("imp_val",20), "crecimiento": st.session_state.get("crec_val",5)
    }
    st.sidebar.success("OK")

preset_sel = st.sidebar.selectbox(t["cargar"], list(st.session_state.presets.keys()))
if st.sidebar.button(t["cargar"]+" ✓"):
    p = st.session_state.presets[preset_sel]
    st.session_state.cf_val = p["cf"]; st.session_state.cv_val = p["cv"]
    st.session_state.k_val = p["k"]; st.session_state.horas_val = p["horas"]
    st.session_state.devs_val = p["devs"]; st.session_state.sem_val = p["semanas"]
    st.session_state.imp_val = p["imprevistos"]; st.session_state.crec_val = p["crecimiento"]
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.header(t["moneda"])
moneda = st.sidebar.selectbox(t["seleccione_moneda"], ["CLP","USD","EUR","MXN","ARS"])
tasas = {"CLP":1, "USD":1/950, "EUR":1/1030, "MXN":1/50, "ARS":1/1.1}
simbolos = {"CLP":"$", "USD":"US$", "EUR":"€", "MXN":"MX$", "ARS":"AR$"}
tasa, simbolo = tasas[moneda], simbolos[moneda]
def formatear(v): return f"{simbolo}{v*tasa:,.0f}" if moneda=="CLP" else f"{simbolo}{v*tasa:,.2f}"

st.sidebar.markdown("---")
st.sidebar.header(t["parametros"])
cf = st.sidebar.number_input(f"{t['cf']} [{moneda}]", value=st.session_state.get("cf_val",350000), step=10000, key="cf_val")
cv = st.sidebar.number_input(f"{t['cv']} [{moneda}]", value=st.session_state.get("cv_val",18000), step=1000, key="cv_val")
k = st.sidebar.number_input(t["k"], value=st.session_state.get("k_val",25.0), step=1.0, key="k_val")
horas_base = st.sidebar.number_input(t["horas"], value=st.session_state.get("horas_val",120), step=10, key="horas_val")
num_desarrolladores = st.sidebar.number_input(t["devs"], value=st.session_state.get("devs_val",2), min_value=1, step=1, key="devs_val")
semanas = st.sidebar.slider(t["semanas"], 4, 24, st.session_state.get("sem_val",6), key="sem_val")
imprevistos_pct = st.sidebar.slider(t["imprevistos"], 0, 50, st.session_state.get("imp_val",20), key="imp_val")
crecimiento_semanal = st.sidebar.slider(t["crecimiento"], 0, 15, st.session_state.get("crec_val",5), key="crec_val")
tipo_sucesion = st.sidebar.radio(t["sucesion"], [t["aritmetica"], t["geometrica"]])

factor_coordinacion = 1 + (num_desarrolladores * (num_desarrolladores - 1) / 20)
k_efectivo = k * factor_coordinacion
def calcular_costo(x, cf, cv, k_eff): return cf + cv * x + k_eff * (x ** 2)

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
    costo_sin = calcular_costo(horas, cf, cv, k_efectivo)
    costo_total = costo_sin * (1 + datos["imprevistos"] / 100)
    desvio = costo_total - costo_base_ref
    desvio_pct = (desvio / costo_base_ref * 100) if costo_base_ref else 0
    resultados.append({"Escenario": nombre, "Horas": round(horas), "Costo sin imprevistos": round(costo_sin),
                       "Imprevistos (%)": round(datos["imprevistos"],1), "Costo Total": round(costo_total),
                       "Desvío vs Base": round(desvio), "Desvío (%)": round(desvio_pct,1)})
df_escenarios = pd.DataFrame(resultados)

m1,m2,m3,m4 = st.columns(4)
m1.metric(t["costo_base"], formatear(calcular_costo(horas_base, cf, cv, k_efectivo)))
m2.metric(t["horas_base"], horas_base)
m3.metric(t["desarrolladores"], num_desarrolladores)
m4.metric(t["k_efectivo"], f"{k_efectivo:.1f}")

tab1, tab2, tab3, tab4, tab5 = st.tabs([t["tab_curva"], t["tab_escenarios"], t["tab_proyeccion"], t["tab_desglose"], t["tab_ahorro"]])

colores = ['#34d399', '#60a5fa', '#fbbf24', '#f87171']

with tab1:
    st.subheader(t["tab_curva"])
    st.latex(r"C(x) = C_f + c_v \cdot x + k_{efectivo} \cdot x^2")
    x_range = np.linspace(max(20, horas_base*0.4), horas_base*1.9, 120)
    y_range = calcular_costo(x_range, cf, cv, k_efectivo)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x_range, y=y_range, mode='lines', name='C(x)', line=dict(color='#60a5fa', width=3)))
    for i, row in df_escenarios.iterrows():
        fig.add_trace(go.Scatter(x=[row["Horas"]], y=[calcular_costo(row["Horas"], cf, cv, k_efectivo)],
                                 mode='markers+text', name=row["Escenario"], marker=dict(size=13, color=colores[i]),
                                 text=[row["Escenario"]], textposition="top center"))
    fig.update_layout(
        template="plotly_dark", height=520, hovermode="x unified",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.4)",
        xaxis_title="Horas de esfuerzo", yaxis_title="Costo total",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption(f"k efectivo actual: {k_efectivo:.2f}  |  Factor de coordinación: {factor_coordinacion:.2f}")

with tab2:
    st.subheader(t["tab_escenarios"])
    figb = px.bar(df_escenarios, x="Escenario", y="Costo Total", color="Escenario", color_discrete_sequence=colores, text="Costo Total")
    figb.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
    figb.update_layout(
        template="plotly_dark", height=500, showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.4)",
        yaxis_title="Costo Total"
    )
    st.plotly_chart(figb, use_container_width=True)
    st.dataframe(
        df_escenarios.style.format({
            "Costo sin imprevistos": lambda x: formatear(x),
            "Costo Total": lambda x: formatear(x),
            "Desvío vs Base": lambda x: formatear(x)
        }),
        use_container_width=True, hide_index=True
    )
    csv = df_escenarios.to_csv(index=False).encode('utf-8')
    st.download_button("📥 CSV", csv, "OPSP_Escenarios.csv", "text/csv")

with tab3:
    st.subheader(t["tab_proyeccion"])
    costo_semanal = calcular_costo(horas_base, cf, cv, k_efectivo) / semanas
    figa = go.Figure()
    for i, row in df_escenarios.iterrows():
        factor = row["Costo Total"] / max(1, calcular_costo(horas_base, cf, cv, k_efectivo))
        a1 = costo_semanal * factor
        sem = np.arange(1, semanas+1)
        if tipo_sucesion == t["aritmetica"]:
            d = a1 * (crecimiento_semanal / 100)
            costos = a1 + (sem-1)*d
        else:
            r = 1 + (crecimiento_semanal / 100)
            costos = a1 * (r ** (sem-1))
        figa.add_trace(go.Scatter(x=sem, y=np.cumsum(costos), mode='lines+markers', name=row["Escenario"], line=dict(color=colores[i], width=3)))
    figa.update_layout(
        template="plotly_dark", height=520,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.4)",
        xaxis_title="Semana / Sprint", yaxis_title="Costo acumulado",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(figa, use_container_width=True)
    tipo_txt = "aritmética" if tipo_sucesion == t["aritmetica"] else "geométrica"
    st.caption(f"Proyección con sucesión {tipo_txt} · Crecimiento semanal: {crecimiento_semanal}%")

with tab4:
    st.subheader(t["tab_desglose"])
    lin = cv * horas_base
    cuad = k_efectivo * (horas_base ** 2)
    sin = calcular_costo(horas_base, cf, cv, k_efectivo)
    imp = sin * (imprevistos_pct / 100)
    desg = pd.DataFrame({"Componente": ["Cf", "cv·x", "k·x²", "Subtotal", f"Imprevistos {imprevistos_pct}%", "Total"],
                         "Valor": [cf, lin, cuad, sin, imp, sin+imp]})
    st.dataframe(desg.style.format({"Valor": lambda x: formatear(x)}), use_container_width=True, hide_index=True)
    st.info(f"k efectivo = {k_efectivo:.1f}")

with tab5:
    st.subheader(t["tab_ahorro"])
    st.markdown("Estimación de horas administrativas liberadas al automatizar procesos.")
    horas_m = st.slider("Horas semanales manuales", 5, 25, 12)
    red = st.slider("Reducción estimada (%)", 50, 90, 75)
    lib = horas_m * red / 100
    st.metric("Horas liberadas / semana", f"{lib:.1f} h")
    st.metric("Horas liberadas / mes", f"{lib*4:.0f} h")

st.caption("OPSP-Pyme · INACAP")
