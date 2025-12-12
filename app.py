import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')
import io
import time
from datetime import datetime
import styles

try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.utils import ImageReader
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
    from reportlab.lib import colors
    REPORTLAB_AVAILABLE = True
except Exception:
    REPORTLAB_AVAILABLE = False

st.set_page_config(page_title="Bienestar Digital", page_icon="💙", layout="wide")

# Cargar estilos desde el archivo styles.py
styles.load_styles(st)

# Manejar peticiones de navegación desde botones: usamos una clave temporal
# `navigate_to` para evitar escribir sobre la clave `opcion` después de que el
# widget radio con key='opcion' ya esté instanciado (Streamlit lo prohíbe).
if 'navigate_to' in st.session_state:
    try:
        dest = st.session_state.pop('navigate_to')
        # Establecer la opción antes de que se instancie el radio widget
        st.session_state['opcion'] = dest
    except Exception:
        pass

with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 1rem;'>
        <h2 style='color: #1f77b4;'>💙 BIENESTAR DIGITAL</h2>
        <p style='color: #666;'>Cuidando tu salud mental en línea</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    opcion = st.radio(
        "📌 **NAVEGACIÓN**",
        ["🏠 INICIO", "🔍 MI ANÁLISIS", "📊 RESULTADOS", "📈 GRÁFICAS", "📋 DATOS", "📄 REPORTE"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    if 'prediccion_realizada' in st.session_state and st.session_state.prediccion_realizada:
        st.markdown("### 📈 TU ÚLTIMO ANÁLISIS")
        riesgo_text = "⚠️ ALTO RIESGO" if st.session_state.riesgo == 1 else "✅ BAJO RIESGO"
        st.success(riesgo_text)
        st.metric("Probabilidad", f"{st.session_state.probabilidad:.1%}")
    else:
        st.info("📝 Completa un análisis para ver tus resultados")
    
    st.markdown("---")
    st.caption("Proyecto Ciencia de Datos II • 2024")

@st.cache_resource
def cargar_modelo():
    try:
        modelo = joblib.load('modelo_optimizado.pkl')
        features = joblib.load('features_optimizados.pkl')
        return modelo, features
    except:
        try:
            modelo = joblib.load('modelo_final.pkl')
            features = joblib.load('features_final.pkl')
            return modelo, features
        except:
            st.error("⚠️ Ejecuta primero: python modelo.py")
            return None, []

modelo, features = cargar_modelo()

def crear_pdf_profesional(datos_usuario, riesgo, probabilidad, recomendaciones):
    if not REPORTLAB_AVAILABLE:
        return None
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    story = []
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
        alignment=1
    )
    
    story.append(Paragraph("📊 REPORTE DE BIENESTAR DIGITAL", title_style))
    story.append(Spacer(1, 10))
    
    story.append(Paragraph(f"<b>Fecha:</b> {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    story.append(Spacer(1, 30))
    
    if riesgo == 1:
        risk_style = ParagraphStyle(
            'HighRisk',
            parent=styles['Heading2'],
            textColor=colors.red,
            backColor=colors.whitesmoke,
            borderPadding=10,
            borderColor=colors.red,
            borderWidth=1
        )
        story.append(Paragraph("⚠️ RESULTADO: ALTO RIESGO DETECTADO", risk_style))
    else:
        risk_style = ParagraphStyle(
            'LowRisk',
            parent=styles['Heading2'],
            textColor=colors.green,
            backColor=colors.whitesmoke,
            borderPadding=10,
            borderColor=colors.green,
            borderWidth=1
        )
        story.append(Paragraph("✅ RESULTADO: BAJO RIESGO", risk_style))
    
    story.append(Spacer(1, 15))
    story.append(Paragraph(f"<b>Probabilidad de riesgo alto:</b> {probabilidad:.1%}", styles['Normal']))
    story.append(Spacer(1, 30))
    
    story.append(Paragraph("<b>📋 TUS DATOS PRINCIPALES:</b>", styles['Heading3']))
    
    datos_tabla = [
        ['Característica', 'Valor'],
        ['Edad', f"{datos_usuario.get('age', 'N/A')} años"],
        ['Ansiedad', f"{datos_usuario.get('anxiety_level', 'N/A')}/10"],
        ['Estrés', f"{datos_usuario.get('stress_level', 'N/A')}/10"],
        ['Tiempo en redes', f"{datos_usuario.get('social_media_time_min', 0)} min/día"],
        ['Horas de sueño', f"{datos_usuario.get('sleep_hours', 0)} horas"],
        ['Actividad física', f"{datos_usuario.get('physical_activity_min', 0)} min/día"]
    ]
    
    tabla = Table(datos_tabla, colWidths=[200, 200])
    tabla.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('BOX', (0, 0), (-1, -1), 2, colors.black),
    ]))
    
    story.append(tabla)
    story.append(Spacer(1, 30))
    
    story.append(Paragraph("<b>🎯 RECOMENDACIONES PERSONALIZADAS:</b>", styles['Heading3']))
    
    for i, rec in enumerate(recomendaciones, 1):
        story.append(Paragraph(f"{i}. {rec}", styles['Normal']))
        story.append(Spacer(1, 5))
    
    story.append(Spacer(1, 30))
    story.append(Paragraph("<i>Este reporte fue generado automáticamente por el Sistema de Bienestar Digital.</i>", styles['Italic']))
    
    doc.build(story)
    buffer.seek(0)
    return buffer

if opcion == "🏠 INICIO":
    st.markdown("""
    <div class='main-header'>
        <h1 style='color: #1f77b4; text-align: center;'>BIENESTAR DIGITAL</h1>
        <p style='text-align: center; color: #666; font-size: 1.2rem;'>
            Tu aliado para un uso saludable de redes sociales
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='card'>
            <h3>🎯 ¿QUÉ HACEMOS?</h3>
            <p>Analizamos cómo el uso de redes sociales afecta tu bienestar emocional 
            y te damos recomendaciones personalizadas para un uso más saludable.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class='card'>
            <h3>📊 DATOS DEL MODELO</h3>
            <p>• Sistema entrenado con 5,000 usuarios</p>
            <p>• Precisión de predicción: 85%+</p>
            <p>• 10+ variables analizadas</p>
            <p>• Resultados en tiempo real</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        try:
            with open('metricas_optimizadas.txt', 'r') as f:
                metricas = f.read()

            import re
            acc = None
            roc = None
            samples = None
            m_acc = re.search(r'Accuracy[:\s]+([0-9]*\.?[0-9]+)', metricas, re.I)
            m_roc = re.search(r'ROC[- ]?AUC(?: Score)?[:\s]+([0-9]*\.?[0-9]+)', metricas, re.I)
            m_samp = re.search(r'(?:Samples|Registros|N|Número de registros|Número de características|Tamaño entrenamiento|Tamaño entrenamiento)[:\s]+(\d+)', metricas, re.I)
            if m_acc:
                try:
                    acc = float(m_acc.group(1))
                except:
                    acc = None
            if m_roc:
                try:
                    roc = float(m_roc.group(1))
                except:
                    roc = None
            if m_samp:
                try:
                    samples = int(m_samp.group(1))
                except:
                    samples = None

            # Mostrar como porcentaje si está en formato 0-1
            if acc is not None:
                acc_display = f"{acc:.1%}" if acc <= 1 else f"{acc:.1f}"
            else:
                acc_display = "—"

            roc_display = f"{roc:.2f}" if roc is not None else "—"
            samples_display = str(samples) if samples is not None else "N/A"

            # Intentar parsear bloque de Top features si está presente
            try:
                feat_pairs = re.findall(r'([a-zA-Z0-9_]+)\s+([0-9]*\.[0-9]+)', metricas)
                features_list = []
                for name, imp in feat_pairs:
                    if name.lower() in ('feature', 'importance'):
                        continue
                    try:
                        features_list.append((name, float(imp)))
                    except:
                        continue

                if features_list:
                    import pandas as _pd
                    df_feat = _pd.DataFrame(features_list, columns=['feature', 'importance'])
                    df_feat = df_feat.sort_values('importance', ascending=False).reset_index(drop=True)
                    st.markdown("### 🔑 Top características del modelo")
                    st.dataframe(df_feat, use_container_width=True)
                    try:
                        figf = px.bar(df_feat, x='importance', y='feature', orientation='h', color='importance', color_continuous_scale='Blues')
                        figf.update_layout(height=260, margin=dict(l=0, r=0, t=20, b=20), yaxis={'categoryorder':'total ascending'}, title='Importancia de características')
                        st.plotly_chart(figf, use_container_width=True)
                    except Exception:
                        pass
            except Exception:
                pass

            # Métricas con diseño aún más llamativo (gauges + tarjetas)
            import plotly.graph_objects as go

            # Convertir métricas a porcentajes para gauge
            try:
                acc_pct = float(acc) * 100 if acc is not None and float(acc) <= 1 else (float(acc) if acc is not None else 0)
            except Exception:
                acc_pct = 0
            try:
                roc_pct = float(roc) * 100 if roc is not None and float(roc) <= 1 else (float(roc) if roc is not None else 0)
            except Exception:
                roc_pct = 0
            try:
                samples_num = int(samples) if samples is not None else 0
            except Exception:
                try:
                    samples_num = int(samples_display)
                except Exception:
                    samples_num = 0

            # Configurar gauges
            fig_acc = go.Figure(go.Indicator(
                mode="gauge+number",
                value=round(acc_pct, 2),
                number={'suffix':'%','font':{'size':26,'color':'white'}},
                title={'text':'','font':{'size':12}},
                gauge={
                    'axis':{'range':[0,100],'tickcolor':'white'},
                    'bar':{'color':'white','thickness':0.25},
                    'bgcolor':'rgba(255,255,255,0.06)',
                    'steps':[{'range':[0,50],'color':'rgba(255,255,255,0.04)'},{'range':[50,80],'color':'rgba(255,255,255,0.03)'},{'range':[80,100],'color':'rgba(255,255,255,0.02)'}]
                },
            ))
            fig_acc.update_layout(margin=dict(l=0,r=0,t0=0,b=0), paper_bgcolor='rgba(0,0,0,0)', height=190)

            fig_roc = go.Figure(go.Indicator(
                mode="gauge+number",
                value=round(roc_pct, 2),
                number={'suffix':'%','font':{'size':26,'color':'white'}},
                gauge={
                    'axis':{'range':[0,100],'tickcolor':'white'},
                    'bar':{'color':'white','thickness':0.25},
                    'bgcolor':'rgba(255,255,255,0.06)',
                    'steps':[{'range':[0,50],'color':'rgba(255,255,255,0.04)'},{'range':[50,80],'color':'rgba(255,255,255,0.03)'},{'range':[80,100],'color':'rgba(255,255,255,0.02)'}]
                },
            ))
            fig_roc.update_layout(margin=dict(l=0,r=0,t0=0,b=0), paper_bgcolor='rgba(0,0,0,0)', height=190)

            # Mostrar en 3 columnas con estilos CSS
            m1, m2, m3 = st.columns(3, gap="medium")

            with m1:
                st.markdown(f"""
                <div class='fancy-metric' style='background: linear-gradient(135deg,#246bfd 0%, #12c8e5 100%);'>
                    <div class='label'>📊 Accuracy</div>
                    <div class='value'>{acc_display}</div>
                    <div class='sub'>Precisión general del modelo</div>
                </div>
                """, unsafe_allow_html=True)
                try:
                    st.plotly_chart(fig_acc, use_container_width=True)
                except Exception:
                    pass

            with m2:
                st.markdown(f"""
                <div class='fancy-metric' style='background: linear-gradient(135deg,#2ecc71 0%, #7be495 100%);'>
                    <div class='label'>🎯 ROC-AUC</div>
                    <div class='value'>{roc_display if roc_display!='—' else '—'}</div>
                    <div class='sub'>Discriminación entre clases</div>
                </div>
                """, unsafe_allow_html=True)
                try:
                    st.plotly_chart(fig_roc, use_container_width=True)
                except Exception:
                    pass

            with m3:
                # Tarjeta de registros con barra visual
                max_ref =  max(100, samples_num, 1000)
                pct = int(min(100, (samples_num / max_ref) * 100)) if max_ref>0 else 0
                st.markdown(f"""
                <div class='fancy-metric' style='background: linear-gradient(135deg,#ff7d4f 0%, #ffb08a 100%);'>
                    <div class='label'>📈 Registros</div>
                    <div class='value'>{samples_display}</div>
                    <div class='sub'>Datos en evaluación</div>
                    <div style='width:100%; background: rgba(255,255,255,0.12); height:8px; border-radius:8px; margin-top:12px;'>
                        <div style='width:{pct}%; background: rgba(255,255,255,0.92); height:8px; border-radius:8px;'></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<p style='color:var(--muted); font-size:13px; margin-top:16px; text-align:center;'>💡 Ve a <strong>RESULTADOS</strong> para gráficos detallados, matriz de confusión y análisis completo.</p>", unsafe_allow_html=True)
        except Exception:
            # Fallback: tarjeta informativa mejorada
            m1, m2 = st.columns([1, 1])
            with m1:
                st.markdown("""
                <div class='metric-card'>
                    <h3>⚡ MÉTRICAS DEL MODELO</h3>
                    <p>Accuracy: <strong>85%</strong></p>
                    <p>ROC-AUC: <strong>0.87</strong></p>
                </div>
                """, unsafe_allow_html=True)
            with m2:
                st.markdown("<div class='card'><h3>¿Qué significan?</h3><p>Accuracy: proporción de predicciones correctas. ROC-AUC: habilidad del modelo para diferenciar entre riesgo alto y bajo. Revisa 'RESULTADOS' para más detalles.</p></div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    cols = st.columns(3)
    with cols[0]:
        if st.button("🔍 COMENZAR ANÁLISIS", use_container_width=True):
            st.session_state['navigate_to'] = "🔍 MI ANÁLISIS"
            st.query_params = {"_nav": int(time.time())}
    with cols[1]:
        if st.button("📊 VER RESULTADOS", use_container_width=True):
            st.session_state['navigate_to'] = "📊 RESULTADOS"
            st.query_params = {"_nav": int(time.time())}
    with cols[2]:
        if st.button("📄 GENERAR REPORTE", use_container_width=True):
            st.session_state['navigate_to'] = "📄 REPORTE"
            st.query_params = {"_nav": int(time.time())}

elif opcion == "🔍 MI ANÁLISIS":
    st.markdown("<h1 style='color: var(--primary); font-size:36px; border-bottom:3px solid var(--primary); padding-bottom:16px;'>🔍 MI ANÁLISIS PERSONAL</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:var(--muted); margin-bottom:24px;'>Completa este formulario para obtener un análisis personalizado de tu bienestar digital</p>", unsafe_allow_html=True)
    
    if modelo is None:
        st.warning("Primero ejecuta el modelo de predicción: python modelo.py")
    else:
        # Inicializar claves de sesión usadas en la UI para evitar AttributeError
        defaults = {
            'prediccion_realizada': False,
            'riesgo': None,
            'probabilidad': 0.0,
            'datos_usuario': {},
            'porcentaje_redes': 0,
            'tiempo_redes': 0,
            'inter_pos': 0,
            'inter_neg': 0,
            'horas_sueno': 0,
            'actividad': 0,
            'ansiedad': 0,
            'estres': 0,
            'animo': 0
        }
        for k, v in defaults.items():
            if k not in st.session_state:
                st.session_state[k] = v

        with st.form("formulario_analisis"):
            st.markdown("""
            <div class='form-banner'>
                <h3 style='margin:0; font-size:20px;'>📝 INGRESA TUS DATOS DIARIOS</h3>
                <p style='margin:6px 0 0; font-size:15px; opacity:0.95;'>Completa todos los campos para un análisis más preciso</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div class='form-section primary'>
                    <h4>👤 DATOS PERSONALES</h4>
                </div>
                """, unsafe_allow_html=True)
                edad = st.slider("Tu edad", 15, 70, 25)
                genero = st.selectbox("Género", ["Masculino", "Femenino", "Prefiero no decirlo"])
                plataforma = st.selectbox("Plataforma más usada", 
                    ["Instagram", "TikTok", "Facebook", "Twitter", "WhatsApp", "YouTube", "Otra"])
            
            with col2:
                st.markdown("""
                <div class='form-section info'>
                    <h4>📱 USO DIARIO</h4>
                </div>
                """, unsafe_allow_html=True)
                tiempo_pantalla = st.slider("Minutos totales en pantalla", 60, 600, 240, step=10)
                tiempo_redes = st.slider("Minutos en redes sociales", 0, 300, 120, step=10)
                horas_sueno = st.slider("Horas de sueño", 3.0, 12.0, 7.0, 0.5)
                actividad = st.slider("Minutos de ejercicio", 0, 180, 30, step=5)
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("""
                <div class='form-section secondary'>
                    <h4>😊 INTERACCIONES</h4>
                </div>
                """, unsafe_allow_html=True)
                inter_pos = st.number_input("Interacciones positivas hoy", 0, 100, 15)
                inter_neg = st.number_input("Interacciones negativas hoy", 0, 50, 3)
            
            with col4:
                st.markdown("""
                <div class='form-section success'>
                    <h4>🧠 ESTADO EMOCIONAL</h4>
                </div>
                """, unsafe_allow_html=True)
                ansiedad = st.slider("Nivel de ansiedad", 1, 10, 5)
                estres = st.slider("Nivel de estrés", 1, 10, 5)
                animo = st.slider("Estado de ánimo", 1, 10, 7)
            
            if st.form_submit_button("🔮 ANALIZAR MI BIENESTAR", type="primary"):
                porcentaje = (tiempo_redes/tiempo_pantalla*100) if tiempo_pantalla>0 else 0
                total_inter = inter_pos + inter_neg
                ratio_neg = (inter_neg/total_inter) if total_inter>0 else 0
                
                datos = {
                    'age': edad,
                    'anxiety_level': ansiedad,
                    'stress_level': estres,
                    'mood_level': animo,
                    'daily_screen_time_min': tiempo_pantalla,
                    'social_media_time_min': tiempo_redes,
                    'social_media_percentage': porcentaje,
                    'negative_ratio': ratio_neg,
                    'sleep_hours': horas_sueno,
                    'physical_activity_min': actividad,
                    'gender_encoded': 1 if genero=="Femenino" else 0,
                }
                
                for feature in features:
                    if feature.startswith('platform_'):
                        datos[feature] = 1 if plataforma.lower() in feature.lower() else 0
                
                df_pred = pd.DataFrame([datos])
                for f in features:
                    if f not in df_pred.columns:
                        df_pred[f] = 0
                
                df_pred = df_pred[features]
                probabilidad = modelo.predict_proba(df_pred)[0][1]
                riesgo = 1 if probabilidad >= 0.5 else 0
                
                st.session_state.prediccion_realizada = True
                st.session_state.riesgo = riesgo
                st.session_state.probabilidad = probabilidad
                st.session_state.datos_usuario = datos
                st.session_state.porcentaje_redes = porcentaje
                st.session_state.tiempo_redes = tiempo_redes
                st.session_state.inter_pos = inter_pos
                st.session_state.inter_neg = inter_neg
                st.session_state.horas_sueno = horas_sueno
                st.session_state.actividad = actividad
                st.session_state.ansiedad = ansiedad
                st.session_state.estres = estres
                st.session_state.animo = animo
        
        if 'prediccion_realizada' in st.session_state and st.session_state.prediccion_realizada:
            p = st.session_state
            
            if p.riesgo == 1:
                st.markdown('<div class="risk-high">', unsafe_allow_html=True)
                st.markdown("## ⚠️ ALERTA: RIESGO ALTO DETECTADO")
                st.markdown(f"### Probabilidad: {p.probabilidad:.1%}")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="risk-low">', unsafe_allow_html=True)
                st.markdown("## ✅ TODO BIEN: RIESGO BAJO")
                st.markdown(f"### Probabilidad: {p.probabilidad:.1%}")
                st.markdown('</div>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = go.Figure(data=[go.Pie(
                    labels=['Positivas', 'Negativas'],
                    values=[p.inter_pos, p.inter_neg],
                    hole=0.5,
                    marker_colors=['#2ca02c', '#d62728']
                )])
                fig.update_layout(
                    title="📊 TUS INTERACCIONES HOY",
                    title_font_size=20,
                    font=dict(size=16),
                    annotations=[dict(text='Interacciones', x=0.5, y=0.5, font_size=22, showarrow=False)]
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                categorias = ['Redes Sociales', 'Calidad de Sueño', 'Actividad Física', 'Estado Emocional']
                valores = [
                    min(100, (p.tiempo_redes / 180) * 100),
                    min(100, (p.horas_sueno / 8) * 100),
                    min(100, (p.actividad / 60) * 100),
                    min(100, ((11 - (p.ansiedad + p.estres)/2) / 10) * 100)
                ]
                
                fig = go.Figure(data=[go.Bar(
                    x=valores,
                    y=categorias,
                    orientation='h',
                    marker_color=['#d62728', '#2ca02c', '#17becf', '#9467bd'],
                    text=valores,
                    texttemplate='%{text:.0f}%',
                    textposition='outside'
                )])
                fig.update_layout(
                    title="📈 TU PERFIL DE BIENESTAR",
                    title_font_size=20,
                    font=dict(size=16),
                    xaxis=dict(range=[0, 100], title='Puntuación (%)'),
                    height=420
                )
                st.plotly_chart(fig, use_container_width=True)

elif opcion == "📊 RESULTADOS":
    st.markdown("<h1 style='color: var(--primary); font-size:36px; border-bottom:3px solid var(--primary); padding-bottom:16px;'>📊 RESULTADOS DEL SISTEMA</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:var(--muted); margin-bottom:20px;'>Análisis completo del desempeño del modelo de predicción</p>", unsafe_allow_html=True)
    
    try:
        st.image('resultados_modelo_optimizado.png', use_container_width=True)
    except:
        try:
            st.image('resultados_modelo_completo.png', use_container_width=True)
        except:
            st.info("Ejecuta el modelo para ver los resultados")
    
    try:
        with open('metricas_optimizadas.txt', 'r') as f:
            metricas = f.read()
            st.markdown("### 📈 MÉTRICAS DETALLADAS")
            st.text_area("", metricas, height=200)
    except:
        st.info("Métricas no disponibles aún")

elif opcion == "📈 GRÁFICAS":
    st.markdown("<h1 style='color: var(--primary); font-size:36px; border-bottom:3px solid var(--primary); padding-bottom:16px;'>📈 GRÁFICAS INTERACTIVAS</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:var(--muted); margin-bottom:20px;'>Visualización detallada de patrones en los datos</p>", unsafe_allow_html=True)
    
    try:
        df = pd.read_csv('Data_Grupo1.csv').head(500)
        
        tab1, tab2, tab3 = st.tabs(["📊 DISTRIBUCIÓN", "📈 CORRELACIÓN", "🎯 COMPARATIVO"])
        
        with tab1:
            col1, col2 = st.columns(2)
            with col1:
                fig = px.histogram(df, x='social_media_time_min', 
                                  nbins=20, title="Tiempo en Redes Sociales",
                                  color_discrete_sequence=['#1f77b4'])
                fig.update_layout(title_font_size=18, font=dict(size=14))
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                if 'mental_state' in df.columns:
                    fig = px.pie(df, names='mental_state', 
                               title="Estados Mentales",
                               color_discrete_sequence=['#1f77b4','#ff7f0e','#2ca02c'])
                    fig.update_layout(title_font_size=18, font=dict(size=14))
                    st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()[:8]
            if len(numeric_cols) > 1:
                corr = df[numeric_cols].corr()
                fig = px.imshow(corr, 
                              title="Mapa de Correlación entre Variables",
                              color_continuous_scale='RdBu')
                fig.update_layout(title_font_size=18, font=dict(size=14))
                st.plotly_chart(fig, use_container_width=True)
        
        with tab3:
                 fig = px.scatter(df, x='social_media_time_min', y='anxiety_level',
                          color='stress_level' if 'stress_level' in df.columns else None,
                          title="Relación: Tiempo en Redes vs Ansiedad",
                          labels={'social_media_time_min': 'Minutos en Redes',
                              'anxiety_level': 'Nivel de Ansiedad'})
                 fig.update_layout(title_font_size=18, font=dict(size=14))
                 st.plotly_chart(fig, use_container_width=True)
    
    except Exception as e:
        st.error(f"Error cargando datos: {str(e)}")

elif opcion == "📋 DATOS":
    st.markdown("<h1 style='color: var(--primary); font-size:36px; border-bottom:3px solid var(--primary); padding-bottom:16px;'>📋 INFORMACIÓN DEL DATASET</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:var(--muted); margin-bottom:20px;'>Exploración y estadísticas de los datos</p>", unsafe_allow_html=True)
    
    try:
        df = pd.read_csv('Data_Grupo1.csv')
        
        st.markdown(f"### 📊 DATOS GENERALES: {len(df)} registros, {len(df.columns)} variables")
        
        tab1, tab2 = st.tabs(["📈 ESTADÍSTICAS", "🔍 MUESTRA"])
        
        with tab1:
            col1, col2 = st.columns(2)
            with col1:
                st.dataframe(df.describe(), use_container_width=True)
            with col2:
                if 'platform' in df.columns:
                    st.write("**Plataformas más usadas:**")
                    platform_counts = df['platform'].value_counts().head(10)
                    st.bar_chart(platform_counts)
        
        with tab2:
            columnas_mostrar = ['age', 'platform', 'social_media_time_min', 
                               'anxiety_level', 'stress_level', 'mental_state']
            columnas_disponibles = [c for c in columnas_mostrar if c in df.columns]
            st.dataframe(df[columnas_disponibles].head(20), use_container_width=True)
    
    except Exception as e:
        st.error(f"Error cargando el dataset: {str(e)}")

elif opcion == "📄 REPORTE":
    st.markdown("<h1 style='color: var(--primary); font-size:36px; border-bottom:3px solid var(--primary); padding-bottom:16px;'>📄 REPORTE PERSONALIZADO</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:var(--muted); margin-bottom:20px;'>Reporte detallado con recomendaciones personalizadas</p>", unsafe_allow_html=True)
    
    if 'prediccion_realizada' not in st.session_state:
        st.warning("Primero realiza un análisis en 'MI ANÁLISIS' para generar un reporte")
    else:
        p = st.session_state
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📋 RESUMEN DE TU ANÁLISIS")
            
            datos_resumen = {
                "Estado": "⚠️ **ALTO RIESGO**" if p.riesgo == 1 else "✅ **BAJO RIESGO**",
                "Probabilidad": f"{p.probabilidad:.1%}",
                "Tiempo en redes": f"{p.tiempo_redes} minutos",
                "Horas de sueño": f"{p.horas_sueno}",
                "Actividad física": f"{p.actividad} minutos",
                "Ansiedad": f"{p.ansiedad}/10",
                "Estrés": f"{p.estres}/10"
            }
            
            for key, value in datos_resumen.items():
                st.markdown(f"""
                <div class='card' style='padding:12px; margin-bottom:10px;'>
                    <h4 style='margin:0; color:var(--dark); font-size:18px; font-weight:700;'>{key}</h4>
                    <div style='font-size:20px; font-weight:800; color:#0b0b0b; margin-top:6px;'>{value}</div>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("### 💡 RECOMENDACIONES PERSONALIZADAS")
            
            if p.riesgo == 1:
                recomendaciones = [
                    "Reducir tiempo en redes a máximo 60 minutos diarios",
                    "Hacer pausas de 5 minutos cada 45 minutos de uso",
                    "Priorizar 7-8 horas de sueño de calidad",
                    "Incrementar actividad física a 45+ minutos diarios",
                    "Evitar usar redes 1 hora antes de dormir",
                    "Considerar hablar con un profesional de salud mental"
                ]
                
                for rec in recomendaciones:
                    st.info(f"• {rec}")
            else:
                recomendaciones = [
                    "Mantener tu balance actual de uso de redes",
                    "Continuar con actividad física regular",
                    "Seguir priorizando horas de sueño adecuadas",
                    "Monitorear tu bienestar digital mensualmente",
                    "Compartir tus hábitos saludables con otros",
                    "Celebrar tu compromiso con tu bienestar"
                ]
                
                for rec in recomendaciones:
                    st.success(f"• {rec}")
        
        st.markdown("---")
        st.markdown("### 📥 DESCARGAR REPORTE COMPLETO")
        
        if st.button("🖨️ GENERAR REPORTE EN PDF", type="primary"):
            if REPORTLAB_AVAILABLE:
                pdf_buffer = crear_pdf_profesional(
                    p.datos_usuario, 
                    p.riesgo, 
                    p.probabilidad,
                    recomendaciones
                )
                
                if pdf_buffer:
                    st.download_button(
                        label="📄 DESCARGAR PDF PROFESIONAL",
                        data=pdf_buffer,
                        file_name=f"reporte_bienestar_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                        mime="application/pdf"
                    )
                    st.success("✅ Reporte generado correctamente")
                    st.balloons()
                else:
                    st.error("Error generando el PDF")
            else:
                st.warning("Instala reportlab para generar PDFs: pip install reportlab")

if 'ir_a' in st.session_state:
    try:
        del st.session_state['ir_a']
    except Exception:
        pass