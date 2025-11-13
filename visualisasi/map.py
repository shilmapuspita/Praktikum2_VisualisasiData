import streamlit as st
import pandas as pd
import numpy as np

st.title("Map")

st.write("Kelompok 11")
st.markdown("""
1. Shilma Puspita - 0110122038
2. Taufik Hidayat - 0110222093
3. Nurhafidudin - 0110222110
""")

df = pd.DataFrame(
    np.random.randn(50, 2)/[10,10] + [15.4589, 75.0078],
    columns=["latitude", "longitude"]
)

st.map(df)