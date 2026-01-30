import streamlit as st

st.title("Conversor de Lempiras a Dólares")

lempiras = st.number_input("Ingrese la cantidad de Lempiras", min_value=0.0)

if st.button("Procesar"):
    dolares = lempiras / 25.00
    st.write(f"El equivalente en dólares es : ${dolares:.2f}")