import streamlit as st

st.set_page_config(page_title="Mi App", page_icon="📊")

st.title("Mi Primera Página Web")
st.write("¡Hola! Esta es mi página creada con Python.")

st.metric("Pacientes", "117")

if st.button("Haz clic"):
    st.success("¡Funciona!")