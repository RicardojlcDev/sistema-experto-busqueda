"""Interfaz Streamlit del sistema experto (placeholder).

Ejecutar:  streamlit run app.py
Toda la lógica vive en core/; aquí solo se muestra y se piden datos.
"""

import streamlit as st

from core.validacion import analizar, cargar_json

st.set_page_config(page_title="Sistema experto de búsqueda", layout="wide")
st.title("Sistema experto: búsqueda y optimización")

archivo = st.file_uploader("Sube un archivo .json", type=["json"])
if archivo is None:
    st.info("Carga un JSON de ejemplos_json/ para comenzar.")
    st.stop()

datos, error = cargar_json(archivo.getvalue())
if error:
    st.error(error)
    st.stop()

hechos = analizar(datos)
st.subheader(f"Archivo: {archivo.name} — tipo detectado: {hechos['tipo']}")
for e in hechos["errores"]:
    st.error(e)
for a in hechos["advertencias"]:
    st.warning(a)
st.json({k: v for k, v in hechos.items() if k not in ("grafo", "laberinto")})
