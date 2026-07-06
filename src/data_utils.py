import pandas as pd

def limpiar_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia y transforma el dataset de jugadores aplicando técnicas 
    de Python vistas en clase (lambdas, manejo de nulos, limpieza).
    """
    df_clean = df.copy()

    if 'valor_mercado' in df_clean.columns:
        media_valor = df_clean['valor_mercado'].mean()
        df_clean['valor_mercado'] = df_clean['valor_mercado'].apply(
            lambda x: media_valor if pd.isna(x) else x
        )

    df_clean['nombre'] = [str(nombre).strip().title() for nombre in df_clean['nombre']]
    df_clean['equipo_id'] = df_clean['equipo_id'].astype(int)
    
    return df_clean

def obtener_resumen_estadistico(df: pd.DataFrame):
    """
    Genera un pequeño resumen usando estructuras de datos (diccionarios).
    """
    resumen = {
        "total_jugadores": len(df),
        "valor_total_mercado": df['valor_mercado'].sum(),
        "posiciones_unicas": set(df['posicion'].unique()) # Uso de sets
    }
    return resumen