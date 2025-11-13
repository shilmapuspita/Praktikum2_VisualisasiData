import streamlit as st

st.title("Praktikum 02 Visualisasi Data")
st.subheader("Bagian 2: Kolom Navigasi")
st.write("Kelompok 11")
st.markdown("""
            1. Shilma Puspita - 0110122038
            2. Taufik Hidayat - 0110222093
            3. Nurhafidudin - 0110222110
            """)

st.sidebar.title("Sidebar")
st.sidebar.radio("Are u A New User", ["Yes", "No"])
st.sidebar.slider("Select a Number", 0,10)
st.sidebar.selectbox("Pilih Visualisasi", ["Bar", "Line", "Area"])

st.area_chart(df)