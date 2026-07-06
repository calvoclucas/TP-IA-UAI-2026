🚀 Proyecto Final: Football Scout IA
Alumno: Lucas Miguel Calvo Coltro | Materia: Python para Inteligencia Artificial (UAI 2026)

📖 Descripción
Sistema web integral diseñado para la automatización de scouting futbolístico mediante el uso de Inteligencia Artificial. La aplicación fusiona el Análisis Exploratorio de Datos (EDA) con Modelos de Lenguaje de Gran Escala (LLM), permitiendo a los usuarios cargar datasets de planteles y realizar consultas en lenguaje natural para la toma de decisiones estratégicas.

🛠️ Stack Tecnológico
Backend: Python 3.12

Framework Web: Streamlit

Inteligencia Artificial: LangChain + LLM (Meta Llama 3.1 / Kimi-K2 vía Hugging Face Inference API)

Análisis de Datos: Pandas / NumPy

⚙️ Integración Técnica
El sistema cumple con los criterios de evaluación integrando los siguientes pilares:

1. Análisis de Datos (data_utils.py)
   Limpieza Eficiente: Aplicación de list comprehensions para normalización de texto.

Programación Funcional: Uso de funciones lambda para el tratamiento de valores nulos y limpieza de métricas.

Modularidad: Funciones parametrizadas para asegurar la trazabilidad y calidad del DataFrame.

2. Capa de Inferencia e Inteligencia Artificial (llm_utils.py)
   Agente de IA: Integración de un agente inteligente capaz de interpretar estructuras de datos tabulares (DataFrames) en lenguaje natural.

Eficiencia: Implementación de caching y manejo de APIs agnósticas (router de Hugging Face), garantizando una latencia mínima y alta disponibilidad.

Seguridad: Gestión de variables de entorno mediante .env y buenas prácticas de seguridad de APIs.

3. Flujo Integrado (app.py)
   Interfaz Dinámica: Dashboard interactivo que permite la carga de archivos, visualización inmediata de datos procesados y consultas contextualizadas.

Integración End-to-End: El usuario sube el archivo, Pandas realiza la sanitización y el LLM responde consultas específicas sobre los datos, creando un asistente de análisis de datos en tiempo real.
