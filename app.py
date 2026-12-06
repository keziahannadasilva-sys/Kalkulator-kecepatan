import streamlit as st

st.set_page_config(page_title="Kalkulator Kecepatan Unduh", page_icon="⚡", layout="centered")

st.title("⚡ Kalkulator Estimasi Unduh Berkas")
st.write("Hitung berapa lama waktu download file berdasarkan kecepatan internet kamu (Mbps).")

with st.sidebar:
    st.header("Cara Hitung")
    st.markdown("Rumus: `Waktu = Ukuran File / Kecepatan`\n\n1 Mbps = 0.125 MB/detik")
    st.info("Ini kecepatan ideal. Aslinya 10-20% lebih lambat.")

col1, col2 = st.columns(2)
with col1:
    file_size = st.number_input("Ukuran File", min_value=0.1, value=1000.0)
with col2:
    file_unit = st.selectbox("Satuan File", ["MB", "GB", "KB", "TB"])
    
speed = st.number_input("Kecepatan Internet (Mbps)", min_value=0.1, value=20.0)

if st.button("Hitung Estimasi", type="primary", use_container_width=True):
    unit_to_mb = {"KB": 1/1024, "MB": 1, "GB": 1024, "TB": 1024*1024}
    size_in_mb = file_size * unit_to_mb[file_unit]
    size_in_megabit = size_in_mb * 8
    total_detik = size_in_megabit / speed
    
    jam = int(total_detik // 3600)
    sisa = total_detik % 3600
    menit = int(sisa // 60)
    detik = int(sisa % 60)
    
    st.success("Hasil Estimasi:")
    if jam > 0:
        st.markdown(f"### ⏳ Estimasi Waktu: {jam} Jam {menit} Menit {detik} Detik")
    elif menit > 0:
        st.markdown(f"### ⏳ Estimasi Waktu: {menit} Menit {detik} Detik")
    else:
        st.markdown(f"### ⏳ Estimasi Waktu: {detik} Detik")
    st.caption(f"Total {total_detik:.2f} detik.")

st.markdown("---")
st.markdown("Dibuat untuk tugas Pengantar TI")