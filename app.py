# Plantilla de streamlit para proyectos
# MPS de manufactura
# Autor: Gerardo Figueroa
# Fecha: 06/06/26
import pandas as pd
import streamlit as st
from mps import modulo_mps, grafica_prediccion, resultado_mps
from controles import modulo_controles

archivo_seleccionado = "datos_manufactura.csv" 
df = pd.read_csv(archivo_seleccionado)
datos_prediccion = "datos_manufactura_prediccion.csv"
df_prediccion = pd.read_csv(datos_prediccion)

# ***************** manejo data frame ************************
# Valores para analisis
data = {
    "Período Evaluado": ["Año 1", "Año 2", "Año 3"],
    "Utilización Capacidad (Consolidada)": ["76.79%", "79.06%", "80.28%"],
    "Eficacia Plan (Schedule Adherence)": ["83.70%", "83.33%", "84.27%"],
    "Volatilidad de Eficacia (Desv. Est.)": ["3.53%", "3.53%", "3.09%"],
    "DDLT Cobertura (Media)": [3088.20, 3568.39, 3716.11],
    "DDLT Máxima (Exposición Riesgo)": [6093.65, 6835.52, 7397.20],
    "Colchón de Absorción Promedio": [349.59, 315.85, 295.53]
}

df_totales = pd.DataFrame(data)
# *************Deficion pagina principal******************
col1, col2 = st.columns([1, 2])  # proporción: más espacio para el título
with col1:
    st.image("images/img_planta.png", width=150)
with col2:
    st.title("Control y Planeación de la Producción (MPS)")
    st.write("Utiliza Machine Leaning (ML) con un modelo de Regresión Lineal")
# Explicacion del programa
with st.expander("Explicación del Programa"):
    st.write("""
            Analiza los datos de producción (MPS) de tres años con un modelo de ML para predecir los siguientes años.
            Se muestra la información del dataframe seleccionandolas es posible abrir/cerrar pestaña.
            Selecciona si deseas la predición o los controles del panel izquierdo para su análisis 
             """)
    col1, col2= st.columns(2)
    with col1:
        st.write("**MPS:** Analiza el plan maestro de producción y su predicción.")
    with col2:
        st.write("**Controles:** Simula los datos del MPS de la semanas utilizando la 'media' analizando los datos si estan fuera del rango.")

#with st.expander(f"Ver vista previa de {archivo_seleccionado} (10 filas)"):
#    st.write(df.head(10))
#st.markdown("---")

#******************* fin programa ppal ***************************

# ******************Definicion panel lateral*************
st.sidebar.image("images/logo_verde.png") #, width=120)
opcion = st.sidebar.selectbox("Informes", ["MPS", "Controles"])

#st.sidebar.header("Configuración")
with st.sidebar:
    #st.title("Panel Lateral")
    st.markdown("---")
    st.write("Plan Maestro de la Producción")
st.write(opcion)
if opcion == "MPS":
    modulo_mps(df,df_prediccion)
    with st.expander("Ver grafica Prediccion", expanded=True):
        fig = grafica_prediccion(df_prediccion)
        st.pyplot(fig)
        resultado_mps(df_totales)
        
if opcion == "Controles":
    modulo_controles(df,datos_prediccion)
   
# *****************fin lateral ***********************

