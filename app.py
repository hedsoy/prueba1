import streamlit as st

st.set_page_config(page_title="Asociación Científica", page_icon="🔬", layout="wide")

st.sidebar.title("🔬 Asociación Científica")
pagina = st.sidebar.radio("Menú", ["Inicio", "Noticias", "Trabajos", "Reglamento", "Sedes", "Contacto", "Redes"])

if pagina == "Inicio":
    st.title("🔬 Asociación Científica")
    st.write("Bienvenidos a nuestra asociación.")
    col1, col2 = st.columns(2)
    col1.metric("Investigadores", "45")
    col2.metric("Publicaciones", "32")

elif pagina == "Noticias":
    st.title("📰 Noticias")
    st.write("**Nuevo descubrimiento** - Investigadores logran avances.")
    st.write("**Convocatoria** - Inscripciones abiertas.")

elif pagina == "Trabajos":
    st.title("📄 Trabajos")
    st.write("• Análisis de hemoglobina")
    st.write("• Factores de riesgo cardiovascular")

elif pagina == "Reglamento":
    st.title("📜 Reglamento")
    st.write("Artículo 1: Disposiciones generales.")

elif pagina == "Sedes":
    st.title("📍 Sedes")
    st.write("**Lima:** Av. Universitaria 123")
    st.write("**Arequipa:** Calle Los Andes 456")

elif pagina == "Contacto":
    st.title("📞 Contacto")
    nombre = st.text_input("Nombre")
    if st.button("Enviar"):
        st.success("Mensaje enviado")

elif pagina == "Redes":
    st.title("📱 Redes Sociales")
    st.markdown("[Facebook](https://facebook.com)")
    st.markdown("[Instagram](https://instagram.com)")

st.markdown("---")
st.markdown("© 2026 Asociación Científica")
