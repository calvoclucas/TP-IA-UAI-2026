import streamlit as st
import os
from dotenv import load_dotenv
import pandas as pd
from src.data_utils import limpiar_dataset
from src.llm_utils import consultar_datos_con_ia

load_dotenv()

st.set_page_config(page_title="Football Scout IA", layout="wide")
st.title("⚽ Football Scout IA - Analista Inteligente")

archivo = st.file_uploader("Cargar CSV de jugadores", type=['csv'])

if archivo:
    df = pd.read_csv(archivo)
    df_limpio = limpiar_dataset(df)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📊 Datos Procesados")
        st.dataframe(df_limpio)
        
    with col2:
        st.subheader("🤖 Consultas con IA")
        pregunta = st.text_input("¿Qué deseas saber sobre estos datos?")
        
        if st.button("Consultar"):
            if not os.getenv("HF_TOKEN"):
                st.error("Error: API Key de Hugging Face no configurada.")
            else:
                with st.spinner("La IA está analizando los datos..."):
                    try:
                        respuesta = consultar_datos_con_ia(df_limpio, pregunta)
                        st.success(respuesta)
                    except Exception as e:
                        st.error(f"Error en la IA: {e}")