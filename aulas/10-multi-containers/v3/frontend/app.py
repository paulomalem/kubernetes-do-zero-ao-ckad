import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="CKAD App", page_icon="☸️", layout="wide")
st.title("☸️ CKAD App - v2")
st.caption(f"Backend: `{API_URL}`")
st.divider()
############################################################################################
def callBackend(path: str):
    try:
        r = requests.get(f"{API_URL}{path}", timeout=5)
        return r.status_code, r.json(), None
    except Exception as e:
        return None, None, str(e)
############################################################################################
st.subheader("Health Check")
if st.button("GET /health"):
    code, data, err = callBackend("/health")
    if err:
        st.error(f"Sem conexão: {err}")
    else:
        st.code(f"HTTP {code}", language="text")
        st.json(data)

st.divider()
############################################################################################
st.subheader("Variáveis de Ambiente")
if st.button("GET /info"):
    code, data, err = callBackend("/info")
    if err:
        st.error(f"Erro: {err}")
    else:
        st.code(f"HTTP {code}", language="text")
        st.json(data)

st.divider()
############################################################################################
st.subheader("Kubernetes Secret")
if st.button("GET /secret-info"):
    code, data, err = callBackend("/secret-info")
    if err:
        st.error(f"Erro: {err}")
    else:
        st.code(f"HTTP {code}", language="text")
        st.json(data)

st.divider()
############################################################################################
st.subheader("Health Probes")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**startupProbe**")
    if st.button("GET /health/startup"):
        code, data, err = callBackend("/health/startup")
        if err:
            st.error(err)
        else:
            color = "normal" if code == 200 else "inverse"
            st.code(f"HTTP {code}", language="text")
            st.json(data)

with col2:
    st.markdown("**readinessProbe**")
    if st.button("GET /health/ready"):
        code, data, err = callBackend("/health/ready")
        if err:
            st.error(err)
        else:
            st.code(f"HTTP {code}", language="text")
            st.json(data)

with col3:
    st.markdown("**livenessProbe**")
    if st.button("GET /health/live"):
        code, data, err = callBackend("/health/live")
        if err:
            st.error(err)
        else:
            st.code(f"HTTP {code}", language="text")
            st.json(data)
