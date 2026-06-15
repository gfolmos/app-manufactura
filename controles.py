# Crea un control dode de acuedo a la semana del MPS grafique Lead_Time y Produccion_Real_Target
# con graficas de velocimetro para observar si esta dentro del rango o no
# Autor: Gerardo Figueroa
# Fecha: 22/05/26 
import streamlit as st
import pandas as pd
import plotly.graph_objects as px

def modulo_controles(df,datos_prediccionp):
    # Configuración de la página
    st.set_page_config(page_title="Dashboard MPS - Analista Senior", layout="wide")
    st.subheader("📊 Simulador de Semanas vs Rendimiento")
    #st.markdown("---")

    # ---------------------------------------------------------
    # MÓDULO 0: Carga de Datos Reales y Creación de df_control
    # ---------------------------------------------------------
    #archivo_seleccionado = "datos_manufactura.csv" 
    #df = pd.read_csv(archivo_seleccionado)

    # Definición del DataFrame de control según tus especificaciones
    data_control = {
        "Métrica": ["Lead_Time_Prov", "Produccion_Real_Target"],
        "min": [1.08, 577.26],
        "median": [2.82, 988.44],
        "max": [4.96, 1373.94]
    }
    df_control = pd.DataFrame(data_control).set_index("Métrica")

    # ---------------------------------------------------------
    # MÓDULO 1: Visualización del Dataframe (Expander)
    # ---------------------------------------------------------
    with st.expander(f"Ver vista previa de {datos_prediccionp} (completo)"):
        st.dataframe(df, use_container_width=True)


    # ---------------------------------------------------------
    # MÓDULO 2: Segmentación y Velocímetros (Gauges)
    # ---------------------------------------------------------
    # sidebar anterior
    #st.sidebar.header("🎛️ Filtros de Producción")
    #semana_seleccionada = st.sidebar.selectbox(
    #    "Selecciona la Semana a Analizar:", 
    #    options=df["Semana"].unique(),
    #    index=0
    #)
    semana_seleccionada = st.slider(
                "Selecciona la Semana a Analizar:", 
                min_value=1, 
                max_value=156, 
                value=1,
                step=1,
                help="Semanas del año."
    )

    # Filtrado del dataframe por la semana seleccionada
    df_filtrado = df[df["Semana"] == semana_seleccionada].iloc[0]

    # Extracción de los valores actuales para la semana elegida
    valor_lt = df_filtrado["Lead_Time_Prov"]
    valor_prod = df_filtrado["Produccion_Real_Target"]

    st.subheader(f"📈 Indicadores de Rendimiento - Semana {semana_seleccionada}")

    # Disposición en dos columnas para los velocímetros
    col1, col2 = st.columns(2)

    with col1:
        # --- VELOCÍMETRO 1: Tiempo Suministro ---
        limits_lt = df_control.loc["Lead_Time_Prov"]
        
        fig_lt = px.Figure(px.Indicator(
            mode="gauge+number",
            value=valor_lt,
            title={'text': "<b>Tiempo Suministro (Lead Time)</b>", 'font': {'size': 18}},
            gauge={
                'axis': {'range': [0, limits_lt['max'] * 1.1], 'tickwidth': 1},
                'bar': {'color': "darkblue"}, 
                'steps': [
                    {'range': [0, limits_lt['min']], 'color': "#FF4B4B"},       # Rojo (<= min)
                    {'range': [limits_lt['min'], limits_lt['median']], 'color': "#FFEB3B"}, # Amarillo (<= median)
                    {'range': [limits_lt['median'], limits_lt['max']], 'color': "#00E676"}  # Verde (<= max)
                ],
            }
        ))
        fig_lt.update_layout(height=350, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_lt, use_container_width=True)

    with col2:
        # --- VELOCÍMETRO 2: Target Producción ---
        limits_prod = df_control.loc["Produccion_Real_Target"]
        
        fig_prod = px.Figure(px.Indicator(
            mode="gauge+number",
            value=valor_prod,
            title={'text': "<b>Target Producción</b>", 'font': {'size': 18}},
            gauge={
                'axis': {'range': [0, limits_prod['max'] * 1.1], 'tickwidth': 1},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, limits_prod['min']], 'color': "#FF4B4B"},       # Rojo
                    {'range': [limits_prod['min'], limits_prod['median']], 'color': "#FFEB3B"}, # Amarillo
                    {'range': [limits_prod['median'], limits_prod['max']], 'color': "#00E676"}  # Verde
                ],
            }
        ))
        fig_prod.update_layout(height=350, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_prod, use_container_width=True)

    # Resumen analítico dinámico con tus datos reales
    st.info(
        f"**Resumen de la Semana {semana_seleccionada}:** "
        f"El Lead Time real registrado es de **{valor_lt:.2f}**, "
        f"mientras que el Target de Producción Real alcanzó las **{valor_prod:.2f}** unidades."
    )