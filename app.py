import streamlit as st
import yfinance as yf
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Aprende a invertir",
    page_icon="📈",
    layout="centered"
)

# Título principal
st.title("📊 Aprende a invertir desde cero")
st.write("Plataforma educativa para entender la bolsa y analizar acciones paso a paso.")
st.caption("⚠️ Contenido educativo. No es asesoramiento financiero.")

# Menú lateral
menu = st.sidebar.selectbox(
    "Menú",
    ["Inicio", "Aprende", "Analiza", "Premium"]
)

# -----------------------
# Página Inicio
# -----------------------
if menu == "Inicio":
    st.header("Bienvenido 👋")
    st.write("""
    Aquí aprenderás:
    - Qué es una acción
    - Cómo analizar empresas
    - Cómo elegir según tu perfil de riesgo

    Usamos automatización para ayudarte a entender, no para decirte qué comprar.
    """)

# -----------------------
# Página educativa
# -----------------------
if menu == "Aprende":
    st.header("📘 Aprende los conceptos clave")
    tema = st.selectbox(
        "Elige un tema",
        ["¿Qué es una acción?", "PER", "Dividendos", "Riesgo"]
    )

    if tema == "¿Qué es una acción?":
        st.write("Una acción representa una parte de una empresa que puedes comprar. Poseerla te da derecho a parte de sus beneficios y voto en decisiones corporativas.")
    elif tema == "PER":
        st.write("El PER mide cuántos años tardarías en recuperar tu inversión con las ganancias actuales de la empresa. PER bajo = generalmente más barato, PER alto = más caro.")
    elif tema == "Dividendos":
        st.write("Los dividendos son pagos que algunas empresas hacen a sus accionistas como recompensa por invertir en la empresa.")
    elif tema == "Riesgo":
        st.write("El riesgo indica la posibilidad de que el valor de tu inversión suba o baje. Riesgo bajo = movimientos pequeños, riesgo alto = movimientos grandes.")

# -----------------------
# Página de análisis
# -----------------------
if menu == "Analiza":
    st.header("🔍 Análisis de acciones")
    
    acciones = st.multiselect(
        "Selecciona acciones a analizar",
        ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA"]
    )
    
    riesgo = st.selectbox("Perfil de riesgo", ["Bajo", "Medio", "Alto"])
    horizonte = st.selectbox("Horizonte temporal", ["Corto", "Medio", "Largo"])

    if st.button("Analizar") and acciones:
        resultados = []
        for accion in acciones:
            info = yf.Ticker(accion).info
            score = 0
            
            # Scoring simple
            if riesgo == "Bajo" and info.get("beta",1) < 1:
                score += 2
            elif riesgo == "Medio" and 1 <= info.get("beta",1) < 1.5:
                score += 2
            elif riesgo == "Alto" and info.get("beta",1) >= 1.5:
                score += 2

            if horizonte == "Largo" and info.get("dividendYield"):
                score += 1

            resultados.append({
                "Acción": accion,
                "Score": score,
                "PER": info.get("trailingPE"),
                "Volatilidad (beta)": info.get("beta")
            })

        df = pd.DataFrame(resultados).sort_values("Score", ascending=False)
        st.dataframe(df)

# -----------------------
# Página Premium
# -----------------------
if menu == "Premium":
    st.header("⭐ Zona Premium")
    st.write("""
    La versión premium incluye:
    - Comparativas avanzadas
    - Explicaciones detalladas de cada métrica
    - Acceso a más acciones
    """)
    st.warning("⚠️ La versión premium requiere suscripción. Actualmente funciona con código manual de prueba.")

    codigo = st.text_input("Introduce tu código premium")
    if codigo == "PREMIUM123":
        st.success("Acceso premium activado")
        st.write("Aquí irían métricas avanzadas y comparativas extendidas.")

