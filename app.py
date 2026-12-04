import streamlit as st
import pandas as pd

st.set_page_config(page_title="Micro-Simulador Térmico", layout="centered")
st.title("🔥 Simulador Web: Intercambiador de Calor")
st.markdown(
    "Calcula el balance de energía entre un fluido caliente y uno frío en tiempo real."
)

st.sidebar.header("⚙️ Parámetros de Operación")
st.sidebar.subheader("Fluido Caliente (Proceso)")

m_cal = st.sidebar.slider("Flujo másico caliente (kg/s)", 0.5, 20.0, 5.0, 0.5)
t_cal_in = st.sidebar.slider(
    "Temperatura entrada caliente (°C)", 50.0, 200.0, 120.0, 1.0
)
t_cal_out = st.sidebar.slider(
    "Temperatura salida deseada (°C)",
    min_value=30.0,
    max_value=t_cal_in - 5.0,
    value=min(70.0, t_cal_in - 5.0),
    step=1.0,
)
cp_cal = st.sidebar.number_input(
    "Cp fluido caliente (kJ/kg·°C)", min_value=0.01, value=4.18
)

st.sidebar.subheader("Fluido Frío (Servicio)")

m_frio = st.sidebar.slider("Flujo másico frío (kg/s)", 0.5, 25.0, 8.0, 0.5)
t_frio_in = st.sidebar.slider(
    "Temperatura entrada fría (°C)", 5.0, 40.0, 20.0, 1.0
)
cp_frio = st.sidebar.number_input(
    "Cp fluido frío (kJ/kg·°C)", min_value=0.01, value=4.18
)

Q_kw = m_cal * cp_cal * (t_cal_in - t_cal_out)
t_frio_out = t_frio_in + Q_kw / (m_frio * cp_frio)
cruce_termico = t_frio_out >= t_cal_in or t_cal_out <= t_frio_in

st.divider()

if cruce_termico:
    st.error(
        "⚠️ La temperatura del fluido caliente debe superar a la del frío "
        "en ambos extremos del intercambiador."
    )
else:
    st.success("✅ El balance cumple la condición de temperatura en ambos extremos.")

col1, col2, col3 = st.columns(3)
col1.metric("Carga Térmica (Q)", f"{Q_kw:.1f} kW")
col2.metric(
    "T° Salida Caliente", f"{t_cal_out:.1f} °C", f"{t_cal_out - t_cal_in:.1f} °C"
)
col3.metric(
    "T° Salida Fría", f"{t_frio_out:.1f} °C", f"+{t_frio_out - t_frio_in:.1f} °C"
)

st.subheader("📊 Perfil de Temperaturas")
datos_grafico = pd.DataFrame(
    {
        "Fluido Caliente (°C)": [t_cal_in, t_cal_out],
        "Fluido Frío (°C)": [t_frio_out, t_frio_in],
    },
    index=["Extremo 1 (Entrada Caliente)", "Extremo 2 (Salida Caliente)"],
)

st.line_chart(datos_grafico)
