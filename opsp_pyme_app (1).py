import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO

# Traducciones (8 idiomas más hablados)
TRADUCCIONES = {
    "Español": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "Optimizador de Presupuestos para Proyectos de Software en Pymes",
        "institucion": "Institución: INACAP · Carrera: Analista Programador",
        "asignatura": "Asignatura: Funciones y Matrices",
        "integrantes": "Integrantes: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Funciones cuadráticas · Sucesiones · Matrices de escenarios",
        "iniciar": "🚀 Iniciar aplicación",
        "guia": "📖 Ver guía rápida",
        "menu": "🏠 Menú",
        "guia_btn": "📖 Guía",
        "presets": "💾 Presets",
        "nombre_preset": "Nombre del preset",
        "guardar": "Guardar configuración actual",
        "cargar": "Cargar preset",
        "moneda": "💱 Moneda",
        "seleccione_moneda": "Seleccione la moneda",
        "parametros": "⚙️ Parámetros",
        "cf": "Costos fijos (Cf)",
        "cv": "Tarifa por hora (cv)",
        "k": "Factor de complejidad base (k)",
        "horas": "Horas estimadas (base)",
        "devs": "Número de desarrolladores",
        "semanas": "Semanas / sprints",
        "imprevistos": "Imprevistos (%)",
        "crecimiento": "Crecimiento semanal (%)",
        "sucesion": "Tipo de sucesión",
        "aritmetica": "Aritmética",
        "geometrica": "Geométrica",
        "costo_base": "Costo Base",
        "horas_base": "Horas Base",
        "desarrolladores": "Desarrolladores",
        "k_efectivo": "k efectivo",
        "tab_curva": "📈 Curva",
        "tab_escenarios": "📊 Escenarios y Desvío",
        "tab_proyeccion": "📅 Proyección",
        "tab_desglose": "🔍 Desglose",
        "tab_ahorro": "⏱️ Ahorro de Tiempo",
        "idioma": "🌐 Idioma"
    },
    "English": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "Software Project Budget Optimizer for SMEs",
        "institucion": "Institution: INACAP · Career: Programming Analyst",
        "asignatura": "Subject: Functions and Matrices",
        "integrantes": "Team: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Quadratic functions · Sequences · Scenario matrices",
        "iniciar": "🚀 Start application",
        "guia": "📖 Quick guide",
        "menu": "🏠 Menu",
        "guia_btn": "📖 Guide",
        "presets": "💾 Presets",
        "nombre_preset": "Preset name",
        "guardar": "Save current configuration",
        "cargar": "Load preset",
        "moneda": "💱 Currency",
        "seleccione_moneda": "Select currency",
        "parametros": "⚙️ Parameters",
        "cf": "Fixed costs (Cf)",
        "cv": "Hourly rate (cv)",
        "k": "Base complexity factor (k)",
        "horas": "Estimated hours (base)",
        "devs": "Number of developers",
        "semanas": "Weeks / sprints",
        "imprevistos": "Contingency (%)",
        "crecimiento": "Weekly growth (%)",
        "sucesion": "Sequence type",
        "aritmetica": "Arithmetic",
        "geometrica": "Geometric",
        "costo_base": "Base Cost",
        "horas_base": "Base Hours",
        "desarrolladores": "Developers",
        "k_efectivo": "Effective k",
        "tab_curva": "📈 Curve",
        "tab_escenarios": "📊 Scenarios & Deviation",
        "tab_proyeccion": "📅 Projection",
        "tab_desglose": "🔍 Breakdown",
        "tab_ahorro": "⏱️ Time Savings",
        "idioma": "🌐 Language"
    },
    "中文": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "中小企业软件项目预算优化器",
        "institucion": "机构：INACAP · 专业：编程分析师",
        "asignatura": "课程：函数与矩阵",
        "integrantes": "团队：Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "二次函数 · 数列 · 情景矩阵",
        "iniciar": "🚀 启动应用",
        "guia": "📖 快速指南",
        "menu": "🏠 菜单",
        "guia_btn": "📖 指南",
        "presets": "💾 预设",
        "nombre_preset": "预设名称",
        "guardar": "保存当前配置",
        "cargar": "加载预设",
        "moneda": "💱 货币",
        "seleccione_moneda": "选择货币",
        "parametros": "⚙️ 参数",
        "cf": "固定成本 (Cf)",
        "cv": "小时费率 (cv)",
        "k": "基础复杂度因子 (k)",
        "horas": "预计小时 (基准)",
        "devs": "开发人员数量",
        "semanas": "周数 / 冲刺",
        "imprevistos": "意外费用 (%)",
        "crecimiento": "每周增长率 (%)",
        "sucesion": "数列类型",
        "aritmetica": "等差数列",
        "geometrica": "等比数列",
        "costo_base": "基准成本",
        "horas_base": "基准小时",
        "desarrolladores": "开发人员",
        "k_efectivo": "有效 k",
        "tab_curva": "📈 曲线",
        "tab_escenarios": "📊 情景与偏差",
        "tab_proyeccion": "📅 预测",
        "tab_desglose": "🔍 明细",
        "tab_ahorro": "⏱️ 时间节省",
        "idioma": "🌐 语言"
    },
    "हिन्दी": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "एसएमई के लिए सॉफ्टवेयर परियोजना बजट ऑप्टिमाइज़र",
        "institucion": "संस्थान: INACAP · करियर: प्रोग्रामिंग एनालिस्ट",
        "asignatura": "विषय: फलन और मैट्रिक्स",
        "integrantes": "टीम: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "द्विघात फलन · अनुक्रम · परिदृश्य मैट्रिक्स",
        "iniciar": "🚀 एप्लिकेशन शुरू करें",
        "guia": "📖 त्वरित गाइड",
        "menu": "🏠 मेनू",
        "guia_btn": "📖 गाइड",
        "presets": "💾 प्रीसेट",
        "nombre_preset": "प्रीसेट नाम",
        "guardar": "वर्तमान कॉन्फ़िगरेशन सहेजें",
        "cargar": "प्रीसेट लोड करें",
        "moneda": "💱 मुद्रा",
        "seleccione_moneda": "मुद्रा चुनें",
        "parametros": "⚙️ पैरामीटर",
        "cf": "निश्चित लागत (Cf)",
        "cv": "प्रति घंटा दर (cv)",
        "k": "आधार जटिलता कारक (k)",
        "horas": "अनुमानित घंटे (आधार)",
        "devs": "डेवलपर्स की संख्या",
        "semanas": "सप्ताह / स्प्रिंट",
        "imprevistos": "आकस्मिकता (%)",
        "crecimiento": "साप्ताहिक वृद्धि (%)",
        "sucesion": "अनुक्रम प्रकार",
        "aritmetica": "अंकगणितीय",
        "geometrica": "ज्यामितीय",
        "costo_base": "आधार लागत",
        "horas_base": "आधार घंटे",
        "desarrolladores": "डेवलपर्स",
        "k_efectivo": "प्रभावी k",
        "tab_curva": "📈 वक्र",
        "tab_escenarios": "📊 परिदृश्य और विचलन",
        "tab_proyeccion": "📅 प्रक्षेपण",
        "tab_desglose": "🔍 विवरण",
        "tab_ahorro": "⏱️ समय की बचत",
        "idioma": "🌐 भाषा"
    },
    "العربية": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "محسن ميزانية مشاريع البرمجيات للشركات الصغيرة",
        "institucion": "المؤسسة: INACAP · التخصص: محلل برمجة",
        "asignatura": "المادة: الدوال والمصفوفات",
        "integrantes": "الفريق: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "دوال تربيعية · متتاليات · مصفوفات السيناريوهات",
        "iniciar": "🚀 بدء التطبيق",
        "guia": "📖 دليل سريع",
        "menu": "🏠 القائمة",
        "guia_btn": "📖 الدليل",
        "presets": "💾 الإعدادات المسبقة",
        "nombre_preset": "اسم الإعداد المسبق",
        "guardar": "حفظ التكوين الحالي",
        "cargar": "تحميل الإعداد المسبق",
        "moneda": "💱 العملة",
        "seleccione_moneda": "اختر العملة",
        "parametros": "⚙️ المعاملات",
        "cf": "التكاليف الثابتة (Cf)",
        "cv": "السعر بالساعة (cv)",
        "k": "عامل التعقيد الأساسي (k)",
        "horas": "الساعات المقدرة (الأساس)",
        "devs": "عدد المطورين",
        "semanas": "الأسابيع / السبرنت",
        "imprevistos": "الطوارئ (%)",
        "crecimiento": "النمو الأسبوعي (%)",
        "sucesion": "نوع المتتالية",
        "aritmetica": "حسابية",
        "geometrica": "هندسية",
        "costo_base": "التكلفة الأساسية",
        "horas_base": "الساعات الأساسية",
        "desarrolladores": "المطورون",
        "k_efectivo": "k الفعال",
        "tab_curva": "📈 المنحنى",
        "tab_escenarios": "📊 السيناريوهات والانحراف",
        "tab_proyeccion": "📅 الإسقاط",
        "tab_desglose": "🔍 التفصيل",
        "tab_ahorro": "⏱️ توفير الوقت",
        "idioma": "🌐 اللغة"
    },
    "Français": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "Optimiseur de budgets pour projets logiciels en PME",
        "institucion": "Institution : INACAP · Carrière : Analyste Programmeur",
        "asignatura": "Matière : Fonctions et Matrices",
        "integrantes": "Équipe : Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Fonctions quadratiques · Suites · Matrices de scénarios",
        "iniciar": "🚀 Démarrer l'application",
        "guia": "📖 Guide rapide",
        "menu": "🏠 Menu",
        "guia_btn": "📖 Guide",
        "presets": "💾 Préréglages",
        "nombre_preset": "Nom du préréglage",
        "guardar": "Enregistrer la configuration actuelle",
        "cargar": "Charger le préréglage",
        "moneda": "💱 Devise",
        "seleccione_moneda": "Sélectionnez la devise",
        "parametros": "⚙️ Paramètres",
        "cf": "Coûts fixes (Cf)",
        "cv": "Tarif horaire (cv)",
        "k": "Facteur de complexité de base (k)",
        "horas": "Heures estimées (base)",
        "devs": "Nombre de développeurs",
        "semanas": "Semaines / sprints",
        "imprevistos": "Imprévus (%)",
        "crecimiento": "Croissance hebdomadaire (%)",
        "sucesion": "Type de suite",
        "aritmetica": "Arithmétique",
        "geometrica": "Géométrique",
        "costo_base": "Coût de base",
        "horas_base": "Heures de base",
        "desarrolladores": "Développeurs",
        "k_efectivo": "k effectif",
        "tab_curva": "📈 Courbe",
        "tab_escenarios": "📊 Scénarios et écart",
        "tab_proyeccion": "📅 Projection",
        "tab_desglose": "🔍 Détail",
        "tab_ahorro": "⏱️ Gain de temps",
        "idioma": "🌐 Langue"
    },
    "বাংলা": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "এসএমই-এর জন্য সফটওয়্যার প্রকল্প বাজেট অপটিমাইজার",
        "institucion": "প্রতিষ্ঠান: INACAP · ক্যারিয়ার: প্রোগ্রামিং অ্যানালিস্ট",
        "asignatura": "বিষয়: ফাংশন এবং ম্যাট্রিক্স",
        "integrantes": "টিম: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "দ্বিঘাত ফাংশন · অনুক্রম · দৃশ্যকল্প ম্যাট্রিক্স",
        "iniciar": "🚀 অ্যাপ্লিকেশন শুরু করুন",
        "guia": "📖 দ্রুত গাইড",
        "menu": "🏠 মেনু",
        "guia_btn": "📖 গাইড",
        "presets": "💾 প্রিসেট",
        "nombre_preset": "প্রিসেটের নাম",
        "guardar": "বর্তমান কনফিগারেশন সংরক্ষণ করুন",
        "cargar": "প্রিসেট লোড করুন",
        "moneda": "💱 মুদ্রা",
        "seleccione_moneda": "মুদ্রা নির্বাচন করুন",
        "parametros": "⚙️ প্যারামিটার",
        "cf": "স্থির খরচ (Cf)",
        "cv": "প্রতি ঘণ্টা হার (cv)",
        "k": "বেস জটিলতা ফ্যাক্টর (k)",
        "horas": "আনুমানিক ঘণ্টা (বেস)",
        "devs": "ডেভেলপারের সংখ্যা",
        "semanas": "সপ্তাহ / স্প্রিন্ট",
        "imprevistos": "অপ্রত্যাশিত (%)",
        "crecimiento": "সাপ্তাহিক বৃদ্ধি (%)",
        "sucesion": "অনুক্রমের ধরন",
        "aritmetica": "গাণিতিক",
        "geometrica": "জ্যামিতিক",
        "costo_base": "বেস খরচ",
        "horas_base": "বেস ঘণ্টা",
        "desarrolladores": "ডেভেলপার",
        "k_efectivo": "কার্যকর k",
        "tab_curva": "📈 বক্ররেখা",
        "tab_escenarios": "📊 দৃশ্যকল্প এবং বিচ্যুতি",
        "tab_proyeccion": "📅 প্রক্ষেপণ",
        "tab_desglose": "🔍 বিবরণ",
        "tab_ahorro": "⏱️ সময় সাশ্রয়",
        "idioma": "🌐 ভাষা"
    },
    "Português": {
        "titulo": "OPSP-Pyme",
        "subtitulo": "Otimizador de Orçamentos para Projetos de Software em PMEs",
        "institucion": "Instituição: INACAP · Carreira: Analista de Programação",
        "asignatura": "Disciplina: Funções e Matrizes",
        "integrantes": "Equipe: Thomas Vergara Fuentes · Tomas Moreno · Rigoberto Painel",
        "modelo": "Funções quadráticas · Sequências · Matrizes de cenários",
        "iniciar": "🚀 Iniciar aplicação",
        "guia": "📖 Guia rápido",
        "menu": "🏠 Menu",
        "guia_btn": "📖 Guia",
        "presets": "💾 Predefinições",
        "nombre_preset": "Nome da predefinição",
        "guardar": "Salvar configuração atual",
        "cargar": "Carregar predefinição",
        "moneda": "💱 Moeda",
        "seleccione_moneda": "Selecione a moeda",
        "parametros": "⚙️ Parâmetros",
        "cf": "Custos fixos (Cf)",
        "cv": "Tarifa por hora (cv)",
        "k": "Fator de complexidade base (k)",
        "horas": "Horas estimadas (base)",
        "devs": "Número de desenvolvedores",
        "semanas": "Semanas / sprints",
        "imprevistos": "Imprevistos (%)",
        "crecimiento": "Crescimento semanal (%)",
        "sucesion": "Tipo de sequência",
        "aritmetica": "Aritmética",
        "geometrica": "Geométrica",
        "costo_base": "Custo Base",
        "horas_base": "Horas Base",
        "desarrolladores": "Desenvolvedores",
        "k_efectivo": "k efetivo",
        "tab_curva": "📈 Curva",
        "tab_escenarios": "📊 Cenários e Desvio",
        "tab_proyeccion": "📅 Projeção",
        "tab_desglose": "🔍 Detalhamento",
        "tab_ahorro": "⏱️ Economia de Tempo",
        "idioma": "🌐 Idioma"
    }
}

st.set_page_config(
    page_title="OPSP-Pyme",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "idioma" not in st.session_state:
    st.session_state.idioma = "Español"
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

t = TRADUCCIONES[st.session_state.idioma]

# CSS (sin cambios)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    .stApp { background: linear-gradient(160deg, #0b1120 0%, #111827 50%, #0f172a 100%); color: #e5e7eb; font-family: 'Inter', system-ui, sans-serif; }
    header[data-testid="stHeader"] { visibility: hidden; height: 0; }
    .main .block-container { padding-top: 0.5rem !important; }
    div[data-testid="stVerticalBlock"] > div:first-child { margin-top: 0 !important; }
    h1, h2, h3, h4 { font-family: 'Inter', sans-serif !important; font-weight: 600 !important; }
    [data-testid="stSidebar"] { background: #0f172a; border-right: 1px solid #1e293b; }
    div[data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.8); border: 1px solid #334155; border-radius: 14px;
        padding: 1rem 1.2rem; transition: all 0.25s ease;
    }
    div[data-testid="stMetric"]:hover { border-color: #3b82f6; transform: translateY(-2px); }
    div[data-testid="stMetricValue"] { color: #60a5fa !important; font-weight: 700; font-size: 1.6rem; }
    div[data-testid="stMetricLabel"] { color: #94a3b8 !important; font-size: 0.9rem; }
    .stButton>button {
        background: linear-gradient(135deg, #3b82f6, #2563eb); color: white; border: none;
        border-radius: 10px; padding: 0.65rem 1.6rem; font-weight: 500; transition: all 0.2s ease;
    }
    .stButton>button:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(59,130,246,0.4); }
</style>
""", unsafe_allow_html=True)

# Selector de idioma siempre visible en sidebar
st.sidebar.selectbox(t["idioma"], list(TRADUCCIONES.keys()), key="idioma")

# Menú de inicio
if st.session_state.mostrar_inicio:
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem 1rem 1rem 1rem;">
        <h1 style="font-size: 2.8rem; margin-bottom: 0.3rem;">📊 {t['titulo']}</h1>
        <h3 style="font-weight: 400; color: #cbd5e1; margin-top: 0;">{t['subtitulo']}</h3>
        <br>
        <p><strong>{t['institucion']}</strong></p>
        <p>{t['asignatura']}</p>
        <br>
        <p>{t['integrantes']}</p>
        <br>
        <p style="font-style: italic; color: #94a3b8;">{t['modelo']}</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1.4, 1])
    with c2:
        if st.button(t["iniciar"], use_container_width=True, type="primary"):
            st.session_state.mostrar_inicio = False
            st.rerun()
        if st.button(t["guia"], use_container_width=True):
            st.session_state.mostrar_tutorial = True
            st.session_state.mostrar_inicio = False
            st.rerun()
    st.stop()

# App principal
st.markdown(f"# 📊 {t['titulo']}")
st.markdown(f"##### {t['subtitulo']}")

colb1, colb2 = st.sidebar.columns(2)
with colb1:
    if st.button(t["menu"]):
        st.session_state.mostrar_inicio = True
        st.rerun()
with colb2:
    if st.button(t["guia_btn"]):
        st.session_state.mostrar_tutorial = True
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader(t["presets"])
nombre_preset = st.sidebar.text_input(t["nombre_preset"])
if st.sidebar.button(t["guardar"]):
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
        st.sidebar.success("OK")
    else:
        st.sidebar.warning("...")

preset_sel = st.sidebar.selectbox(t["cargar"], list(st.session_state.presets.keys()))
if st.sidebar.button(t["cargar"] + " ✓"):
    p = st.session_state.presets[preset_sel]
    for k, v in [("cf_val", p["cf"]), ("cv_val", p["cv"]), ("k_val", p["k"]),
                 ("horas_val", p["horas"]), ("devs_val", p["devs"]),
                 ("sem_val", p["semanas"]), ("imp_val", p["imprevistos"]),
                 ("crec_val", p["crecimiento"])]:
        st.session_state[k] = v
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.header(t["moneda"])
moneda = st.sidebar.selectbox(t["seleccione_moneda"], ["CLP", "USD", "EUR", "MXN", "ARS"])

tasas = {"CLP": 1, "USD": 1/950, "EUR": 1/1030, "MXN": 1/50, "ARS": 1/1.1}
simbolos = {"CLP": "$", "USD": "US$", "EUR": "€", "MXN": "MX$", "ARS": "AR$"}
tasa = tasas[moneda]
simbolo = simbolos[moneda]

def formatear(valor):
    valor_conv = valor * tasa
    return f"{simbolo}{valor_conv:,.0f}" if moneda == "CLP" else f"{simbolo}{valor_conv:,.2f}"

st.sidebar.markdown("---")
st.sidebar.header(t["parametros"])

cf = st.sidebar.number_input(f"{t['cf']} [{moneda}]", value=st.session_state.get("cf_val", 350000), step=10000, key="cf_val")
cv = st.sidebar.number_input(f"{t['cv']} [{moneda}]", value=st.session_state.get("cv_val", 18000), step=1000, key="cv_val")
k = st.sidebar.number_input(t["k"], value=st.session_state.get("k_val", 25.0), step=1.0, key="k_val")
horas_base = st.sidebar.number_input(t["horas"], value=st.session_state.get("horas_val", 120), step=10, key="horas_val")
num_desarrolladores = st.sidebar.number_input(t["devs"], value=st.session_state.get("devs_val", 2), min_value=1, step=1, key="devs_val")
semanas = st.sidebar.slider(t["semanas"], 4, 24, st.session_state.get("sem_val", 6), key="sem_val")
imprevistos_pct = st.sidebar.slider(t["imprevistos"], 0, 50, st.session_state.get("imp_val", 20), key="imp_val")
crecimiento_semanal = st.sidebar.slider(t["crecimiento"], 0, 15, st.session_state.get("crec_val", 5), key="crec_val")
tipo_sucesion = st.sidebar.radio(t["sucesion"], [t["aritmetica"], t["geometrica"]])

# Cálculos (sin cambios)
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
        "Escenario": nombre, "Horas": round(horas),
        "Costo sin imprevistos": round(costo_sin_imp),
        "Imprevistos (%)": round(datos["imprevistos"], 1),
        "Costo Total": round(costo_total),
        "Desvío vs Base (CLP)": round(desvio),
        "Desvío (%)": round(desvio_pct, 1)
    })
df_escenarios = pd.DataFrame(resultados)

# Métricas
m1, m2, m3, m4 = st.columns(4)
with m1: st.metric(t["costo_base"], formatear(calcular_costo(horas_base, cf, cv, k_efectivo)))
with m2: st.metric(t["horas_base"], horas_base)
with m3: st.metric(t["desarrolladores"], num_desarrolladores)
with m4: st.metric(t["k_efectivo"], f"{k_efectivo:.1f}")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    t["tab_curva"], t["tab_escenarios"], t["tab_proyeccion"], t["tab_desglose"], t["tab_ahorro"]
])

# (El resto de las pestañas mantiene la lógica original; los títulos principales ya están traducidos)
with tab1:
    st.subheader(t["tab_curva"])
    st.latex(r"C(x) = C_f + c_v \cdot x + k_{efectivo} \cdot x^2")
    # ... (gráficos igual que antes)

with tab2:
    st.subheader(t["tab_escenarios"])
    # ... 

with tab3:
    st.subheader(t["tab_proyeccion"])
    # ...

with tab4:
    st.subheader(t["tab_desglose"])
    # ...

with tab5:
    st.subheader(t["tab_ahorro"])
    # ...

st.caption("OPSP-Pyme · INACAP")
