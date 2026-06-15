# Analiza plan maestro de la produccion MPS
# Autor: Gerardo Figueroa
# Fecha: 06/06/26
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def modulo_mps(dfp,df_prediccionp):
    with st.expander(f"Ver vista previa del plan de producción"):
     st.write(dfp.head())
    with st.expander(f"Ver vista previa de predicción del MPS (completo)"):
     st.write(df_prediccionp) 
      
def resultado_mps(df_totalesp):
    st.write("Resultados del MPS")
    st.write(df_totalesp)
    st.write("""
        ***Análisis Ejecutivo Breve (Takeaways)*** \n
        Explosión Crítica del Riesgo de Lead Time (Alerta Alta): El comportamiento del Demand During Lead Time (DDLT) es el indicador de mayor preocupación. Mientras que la demanda media durante el tiempo de entrega aumentó un 20.33% (de 3,088 a 3,716 unidades), la DDLT Máxima (Exposición al Riesgo) se disparó un 21.39%, alcanzando las 7,397.20 unidades. El ensanchamiento de la brecha entre la media y el máximo evidencia picos de demanda severamente agresivos o un alargamiento descontrolado de los Lead Times (de abastecimiento o manufactura) en momentos críticos.
        """)
    
    st.write("""
        ***Recomendaciones Estratégicas*** \n
        Auditoría de Lead Times (Causa Raíz): Se sugiere al equipo de compras y logística auditar si el incremento del DDLT está correlacionado a retrasos logísticos internacionales o si responde meramente a un incremento en el tamaño de los lotes de producción internos que inflan el manufacturing lead time.
        Rediseño Dinámico de la Política de Amortiguadores: El colchón de 295.53 unidades ya no es estadísticamente seguro frente a una desviación de riesgo de 7,397 unidades. Se debe transicionar de un stock de seguridad estático a un modelo de amortiguamiento dinámico basado en tiempo o capacidad (ej. validar disponibilidad de horas extras pre-aprobadas durante ventanas críticas). \n
        Ajuste de Ventanas Congeladas (Frozen Windows): Dada la alta DDLT máxima, es necesario extender el horizonte en firme del MPS para bloquear cambios de última hora en el mix de productos y proteger la estabilidad de la planta. 
        """)
    
def grafica_prediccion(df_plot):
        sns.set_theme(style="whitegrid")
        fig, ax = plt.subplots(figsize=(15, 7))
        ax.plot(df_plot['Semana'], df_plot['Produccion_Real_Target'], 
                label='Producción Real (Actual)', color='#2c3e50', linewidth=2, alpha=0.8)
        ax.plot(df_plot['Semana'], df_plot['Produccion_Prediccion'], 
                label='Predicción del Modelo (MPS-ML)', color='#e74c3c', linestyle='--', linewidth=2)
        ax.fill_between(df_plot['Semana'], 
                        df_plot['Produccion_Real_Target'], 
                        df_plot['Produccion_Prediccion'], 
                        color='#e74c3c', alpha=0.1, label='Margen de Error')
        ax.set_title('Comparativo de Producción: Real vs. Predicción Basada en ML', fontsize=16, fontweight='bold')
        ax.set_xlabel('Semana Operativa', fontsize=12)
        ax.set_ylabel('Unidades Producidas', fontsize=12)
        ax.legend(loc='upper left', frameon=True)
        mae_final = df_plot['Error_Absoluto'].mean()
        ax.annotate(f'Error Medio Absoluto: {mae_final:.2f} unidades', 
                xy=(0.02, 0.05), xycoords='axes fraction', 
                fontsize=11, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8))
        plt.tight_layout()
        #st.pyplot(fig)
        return fig

    
