import streamlit as st
import pandas as pd
import numpy as np

st.title("Column")

st.write("Kelompok 11")
st.markdown("""
1. Shilma Puspita - 0110122038
2. Taufik Hidayat - 0110222093
3. Nurhafidudin - 0110222110
""")

col1, col2 = st.columns(2)

col1.write("Ini adalah kolom pertama")
col1.image("praktikum1/assets/meng1.jpeg", caption)
col2.write("Ini adalah kolom kedua")