import streamlit as st


st.title("Praktikum 2 Visualisasi Data")
st.subheader("Alert")

st.write("Kelompok 11")
st.markdown("""
- Shilma Puspita - 0110122038  
- Taufik Hidayat - 0110122093  
- Nurhafidudin - 0110222110
""")

# Menampilkan berbagai jenis notifikasi (alert)
st.success("Data berhasil dimuat!")       # Notifikasi sukses
st.warning("Harap periksa kembali input Anda!")  # Notifikasi peringatan
st.info("Silakan isi data terlebih dahulu.")      # Notifikasi informasi
st.error("Terjadi kesalahan saat memproses data!")  # Notifikasi error

# Contoh penggunaan st.exception tanpa memicu error sungguhan
try:
    x = 10 / 2  # operasi normal (tidak error)
except Exception as e:
    st.exception(e)
else:
    st.info("Tidak ada error yang terjadi.")