import streamlit as st

# Función de conversión
def c_to_f(celsius: float) -> float:
    return celsius * 9/5 + 32

st.set_page_config(page_title="Conversor °C ↔ °F", layout="centered")

st.title("🌡️ Conversor de Temperatura")
st.write("Convierte entre grados Celsius y Fahrenheit de manera sencilla.")

# Selector de dirección de conversión
opcion = st.radio(
    "Selecciona el tipo de conversión:",
    ("Celsius → Fahrenheit", "Fahrenheit → Celsius")
)

# Entrada del usuario
valor = st.number_input("Ingresa la temperatura:", value=0.0, step=0.1, format="%.2f")

# Conversión según la opción
if opcion == "Celsius → Fahrenheit":
    resultado = c_to_f(valor)
    st.success(f"✅ {valor:.2f} °C = {resultado:.2f} °F")
else:
    resultado = (valor - 32) * 5/9
    st.success(f"✅ {valor:.2f} °F = {resultado:.2f} °C")

# Mostrar fórmula
if st.checkbox("📘 Mostrar fórmula usada"):
    if opcion == "Celsius → Fahrenheit":
        st.latex(r"T_{(°F)} = T_{(°C)} \times \frac{9}{5} + 32")
    else:
        st.latex(r"T_{(°C)} = (T_{(°F)} - 32) \times \frac{5}{9}")
