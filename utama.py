import os
import pandas as pd
import streamlit as st

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Katalog Lego Digital", layout="wide")

# --- 1. BANNER ATAS ---
if os.path.exists("anggrekku.jpeg"):
    st.image("anggrekku.jpeg", use_container_width=True)

st.title("🧱 Koleksi Lego Berdasarkan Kategori")
st.write("Selamat datang di galeri digital kami. Silakan jelajahi koleksi terbaik kami.")
st.divider()

# --- 2. PROSES DATA ---
try:
    if os.path.exists("data_anggrek1.csv"):
        # Load data
        df = pd.read_csv("data_anggrek1.csv")

        # Bersihkan data: Hapus baris yang nama atau fotonya kosong
        df = df.dropna(subset=["nama", "foto"])

        # Ambil daftar kategori unik
        daftar_kategori = df["kategori"].unique()

        # Looping Per Kategori
        for kat in daftar_kategori:
            st.header(f"📦 Kategori {str(kat).capitalize()}")
            data_per_kat = df[df["kategori"] == kat]

            # Menggunakan susunan baris demi baris, di mana tiap baris berisi 2 produk (agar space kanan cukup luas)
            # Anda juga bisa mengubah st.columns(2) menjadi st.columns(1) jika ingin 1 baris penuh untuk 1 lego mewah.
            cols = st.columns(2)

            for index, row in data_per_kat.reset_index().iterrows():
                # Tentukan kolom utama tempat produk ini akan muncul (kiri atau kanan)
                with cols[index % 2]:
                    
                    # --- CONTAINER PRODUK ---
                    # Membuat sub-kolom di dalam produk: Kiri untuk Foto (rasio 5), Kanan untuk Deskripsi (rasio 6)
                    sub_col_foto, sub_col_detail = st.columns([5, 6])
                    
                    # --- KOLOM KIRI: PROSES MULTIPLE FOTO ---
                    with sub_col_foto:
                        list_foto = [
                            f.strip()
                            for f in str(row["foto"]).split(",")
                            if f.strip()
                        ]

                        if len(list_foto) > 1:
                            tabs = st.tabs([f"Foto {i+1}" for i in range(len(list_foto))])
                            for i, file_foto in enumerate(list_foto):
                                with tabs[i]:
                                    if os.path.exists(file_foto):
                                        st.image(file_foto, use_container_width=True)
                                    else:
                                        st.caption(f"⚠️ {file_foto} tidak ditemukan")

                        elif len(list_foto) == 1:
                            file_foto = list_foto[0]
                            if os.path.exists(file_foto):
                               st.image(file_foto, use_container_width=True)
                            else:
                                st.warning(f"Foto {file_foto} tidak ditemukan")
                        else:
                            st.error("Foto tidak tersedia")

                    # --- KOLOM KANAN: INFO & DESKRIPSI PRODUK ---
                    with sub_col_detail:
                        st.subheader(row["nama"])
                        
                        # Format harga ke Rupiah
                        harga_rp = f"{row['harga']:,}".replace(",", ".")
                        st.markdown(f"### **Rp {harga_rp}**")
                        
                        # Tampilkan Deskripsi Produk dari CSV (Gunakan nilai default jika kosong)
                        deskripsi_teks = row["deskripsi"] if "deskripsi" in row and pd.notna(row["deskripsi"]) else "Tidak ada deskripsi untuk produk ini."
                        st.markdown(f"*{deskripsi_teks}*")
                        
                        st.write("") # Jarak tipis
                        
                        # Styling Status
                        status = row["status"]
                        if str(status).lower() == "ready":
                            st.success(f"✅ {status}")
                        else:
                            st.info(f"⏳ {status}")

                    st.write("---")  # Garis pembatas antar produk

            st.divider()  # Garis pembatas antar kategori

    else:
        st.error("❌ File 'data_anggrek1.csv' tidak ditemukan di folder ini.")

except Exception as e:
    st.error(f"❌ Terjadi kesalahan sistem: {e}")


# --- 3. FOOTER & KONTAK ---
st.write("")
st.write("")
st.subheader("📞 Hubungi Kami")

col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown(
        """
    **Alamat Toko Lego:**  
    Jl. Anggrek Indah No. 123,  
    Kecamatan Bunga, Kota Flora,  
    Jawa Barat.
    """
    )

with col_info2:
    # Ganti nomor HP di bawah ini dengan nomor Anda (format 62)
    no_hp = "6289652994616"
    pesan_wa = "Halo, saya tertarik dan ingin lebih tau tentang Lego yang ada di katalog Anda."
    
    link_wa = f"https://wa.me/{no_hp}?text={pesan_wa.replace(' ', '%20')}"

    st.markdown("**Bantuan & Pemesanan:**")
    st.link_button("💬 Ingin Tau Lebih Lanjut?, Hubungi Kami Sekarang via WhatsApp", link_wa)
    st.write("")
    st.caption("© 2026 Katalog Lego Digital - Semua Hak Dilindungi")