import os 
from openai import OpenAI
import streamlit as st

def consultar_datos_con_ia(df, query):
    token = os.getenv("HF_TOKEN")
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=token,
    )
    
    data_context = df.to_string() 
    
    completion = client.chat.completions.create(
        model="meta-llama/Llama-3.1-8B-Instruct", 
        messages=[
            {
                "role": "system",
                "content": f"Eres un analista de fútbol experto. Responde preguntas basadas en este dataset: {data_context}"
            },
            {"role": "user", "content": query}
        ],
    )
    return completion.choices[0].message.content