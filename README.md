Autor: Gerardo Figueroa
Fechas: 06/06/26
# 📈 Master Production Schedule (MPS) & Predictive Analytics AppUna plataforma interactiva e industrial para el Control y Planeación de la Producción (MPS). 
Esta aplicación web combina el poder de Streamlit para la visualización ágil y Machine Learning (Regresión Lineal) para proyectar variables críticas de manufactura 
a partir de datos históricos de tres años, permitiendo mitigar riesgos de capacidad y simular desviaciones operativas en tiempo real.

## 🎯 Características Principales
## 📊 Módulo MPS & Analítica Predictiva:
Evalúa la utilización consolidada de la capacidad, adherencia a planes (Schedule Adherence) y variabilidad histórica mediante un modelo predictivo basado en Regresión Lineal.
## 🛠️ Control & Simulación Operativa: 
Monitorea y simula el comportamiento de las semanas de producción basándose en medias estadísticas para detectar desviaciones fuera de rango y mitigar el riesgo de desborde de inventario o retrasos.

## 📉 Gráficos Dinámicos Integrados: 
Renderizado automático de proyecciones a través de componentes analíticos visuales integrados en el flujo de trabajo (st.pyplot).

## 🎛️ Panel de Navegación Lateral Semántico: 
Interfaz limpia con barra lateral dedicada a la segmentación de informes, configuración y marcas de la planta de producción.

## 🏗️ Estructura del Proyecto
El repositorio cuenta con una distribución modular que separa el código de la interfaz de la lógica de negocio, las simulaciones matemáticas y el análisis en cuadernos de ciencia de datos:Plaintext.

```text
.
├── images/
│   ├── img_planta.png                   # Identidad visual de la planta manufacturera
│   └── logo_verde.png                   # Logotipo corporativo para el panel lateral
├── app.py                               # Orquestador e interfaz principal de Streamlit
├── controles.py                         # Lógica y funciones del módulo de simulación de controles
├── mps.py                               # Lógica analítica, gráficos y resultados del Plan Maestro
├── datos_manufactura.csv                # Datos históricos de producción (3 años)
├── datos_manufactura_prediccion.csv     # Set de datos con las proyecciones y variables predictivas
├── manufactura.ipynb                    # Cuaderno Jupyter con el entrenamiento y pruebas del modelo ML
└── requirements.txt                     # Dependencias empaquetadas del entorno de ejecución


## 🛠️ Requisitos Previos e Instalación
Sigue estos pasos detallados para configurar un entorno aislado y ejecutar la aplicación de forma local:
1. Clonar el RepositorioBashgit clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio
2. Configurar el Entorno Virtual
Nota técnica: Las dependencias del archivo requirements.txt deben incluir al menos:
streamlit, pandas, matplotlib, scikit-learn (o las librerías nativas con las que se construyeron los módulos mps y controles).
## 🚀 Cómo Ejecutar la AplicaciónPara desplegar el servidor web de desarrollo local y visualizar el panel de control industrial, ejecuta el siguiente comando
 desde la raíz del proyecto:
Bashstreamlit run app.py
Una vez inicializado el proceso, el sistema indicará las direcciones de acceso. Puedes abrir de forma automática en tu navegador:Local URL: http://localhost:8501💡 Guía de Operación de los MódulosAl ingresar a la plataforma, podrás alternar entre dos pantallas clave a través del menú desplegable "Informes" situado en la barra lateral:Modulo 1: Plan Maestro de Producción (MPS)Despliega el análisis consolidado de indicadores clave a lo largo del tiempo, tales como la utilización de capacidad, la volatilidad de la eficacia y la DDLT (Demand Lead Time) de cobertura. Muestra un gráfico predictivo lineal de los periodos futuros para facilitar la toma de decisiones estratégicas.Modulo 2: Controles de PlantaPermite simular y supervisar la consistencia de los datos semanales de producción frente a promedios históricos. Su objetivo principal es alertar visualmente si alguna métrica se encuentra fuera de los umbrales seguros definidos por la ingeniería de procesos.🧱 Métricas Base Evaluadas por el SistemaEl núcleo matemático visualiza y procesa los siguientes indicadores consolidados:Período EvaluadoUtilización CapacidadEficacia Plan (Schedule Adherence)Volatilidad de EficaciaDDLT Cobertura (Media)DDLT Máxima (Riesgo)Colchón de AbsorciónAño 176.79%83.70%3.53%3088.206093.65349.59Año 279.06%83.33%3.53%3568.396835.52315.85Año 380.28%84.27%3.09%3716.117397.20295.53Desarrollado con fines de optimización industrial y analítica predictiva avanzada.
