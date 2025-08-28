import streamlit as st
import traceback

# CONFIG: llama a set_page_config lo más arriba posible
st.set_page_config(page_title="Conversor °C ↔ °F", layout="centered")

def c_to_f(c: float) -> float:
    return c * 9/5 + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5/9

def main():
    try:
        st.title("🌡️ Conversor de Temperaturas")
        st.write("Convierte entre Celsius y Fahrenheit. Esta versión incluye manejo de errores y historial en sesión.")

        # Barra lateral con opciones
        with st.sidebar:
            st.header("Opciones")
            modo = st.radio("Dirección de conversión:", ("C → F", "F → C"))
            mostrar_pasos = st.checkbox("Mostrar cálculo paso a paso", value=False)
            conservar_historial = st.checkbox("Conservar historial (session)", value=True)

        # Campo de entrada
        if modo == "C → F":
            temp = st.number_input("Temperatura en °C", value=0.0, step=0.1, format="%.2f")
            resultado = c_to_f(temp)
            texto = f"{temp:.2f} °C = {resultado:.2f} °F"
        else:
            temp = st.number_input("Temperatura en °F", value=32.0, step=0.1, format="%.2f")
            resultado = f_to_c(temp)
            texto = f"{temp:.2f} °F = {resultado:.2f} °C"

        st.success(texto)

        # Mostrar pasos si lo desea el usuario
        if mostrar_pasos:
            st.markdown("**Cálculo paso a paso:**")
            if modo == "C → F":
                paso1 = temp * 9
                paso2 = paso1 / 5
                paso3 = paso2 + 32
                st.write(f"{temp} × 9 = {paso1}")
                st.write(f"{paso1} ÷ 5 = {paso2}")
                st.write(f"{paso2} + 32 = {paso3}")
            else:
                paso1 = temp - 32
                paso2 = paso1 * 5
                paso3 = paso2 / 9
                st.write(f"{temp} - 32 = {paso1}")
                st.write(f"{paso1} × 5 = {paso2}")
                st.write(f"{paso2} ÷ 9 = {paso3}")

        # Historial simple en session_state
        if conservar_historial:
            if "historial" not in st.session_state:
                st.session_state.historial = []
            # Inserta al inicio y limita a últimas 20
            if len(st.session_state.historial) == 0 or st.session_state.historial[0] != texto:
                st.session_state.historial.insert(0, texto)
                st.session_state.historial = st.session_state.historial[:20]

            st.markdown("#### Historial (últimas conversiones)")
            for i, h in enumerate(st.session_state.historial, start=1):
                st.write(f"{i}. {h}")

    except Exception:
        # Muestra la traza completa en la interfaz para facilitar debugging
        st.error("Ha ocurrido un error al ejecutar la aplicación. Revisa la traza para más detalles.")
        st.exception(traceback.format_exc())

if __name__ == "__main__":
    main()

