import sqlite3

import streamlit as st

from executar import executar

st.title("Da venda à receita por categoria")
st.write("Execute as quatro etapas com seis itens de venda fictícios.")
if st.button("Executar pipeline"):
    with sqlite3.connect(":memory:") as banco:
        resultado = executar(banco, st.write)
    st.table([
        {"Categoria": categoria, "Unidades": unidades, "Receita (R$)": centavos / 100}
        for categoria, unidades, centavos in resultado
    ])
