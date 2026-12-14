
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# KONFIGURASI APLIKASI
# =====================================

st.set_page_config(
    page_title="OZ.Zy Online Store Dashboard",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# TAMPILAN
# =====================================

st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128,128,128,0.08);
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🏪 OZ.Zy STORE")

menu = st.sidebar.radio(
    "MENU UTAMA",
    [
        "Dashboard",
        "Data Produk",
        "Pembelian",
        "Persediaan Stok",
        "Penjualan",
        "Sinkronisasi Marketplace",
        "Manajemen Harga",
        "Biaya Operasional",
        "Laporan Laba Rugi",
        "Arus Kas",
        "Pengaturan"
    ]
)

st.sidebar.divider()
st.sidebar.caption("OZ.Zy Online Store Management System")

# =====================================
# HALAMAN DASHBOARD
# =====================================

if menu == "Dashboard":

    st.title("📊 OZ.Zy Online Store Dashboard")

    st.caption(
        "Pusat pengelolaan penjualan, pembelian, "
        "persediaan, dan keuntungan toko online."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Penjualan", "Rp0")
    col2.metric("Total Pembelian", "Rp0")
    col3.metric("Laba Bersih", "Rp0")
    col4.metric("Biaya Operasional", "Rp0")

    st.divider()

    st.subheader("Grafik Penjualan dan Laba")

    data = pd.DataFrame({
        "Bulan": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"],
        "Penjualan": [0, 0, 0, 0, 0, 0],
        "Laba": [0, 0, 0, 0, 0, 0]
    })

    fig = px.bar(
        data,
        x="Bulan",
        y=["Penjualan", "Laba"],
        barmode="group",
        title="Penjualan dan Laba Bulanan"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Status Sistem")

    st.info(
        "Dashboard berhasil dijalankan. "
        "Database dan integrasi marketplace akan "
        "diaktifkan pada tahap berikutnya."
    )

# =====================================
# HALAMAN MENU LAINNYA
# =====================================

else:

    st.title(menu)

    st.info(
        f"Halaman {menu} sudah disiapkan. "
        "Fungsinya akan kita bangun secara bertahap."
    )
