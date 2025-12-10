import streamlit as st

#halaman utama
st.title ('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')


menu  = st.sidebar.selectbox("PILIH APLIKASI",["luas persegi","luas persegi panjang","luas segitiga","luas lingkaran"])


if menu == "luas persegi":

    st.image("https://cilacapklik.com/wp-content/uploads/2022/06/Rumus-Luas-Dan-Keliling-Persegi.png", width=400
    )
    st.subheader("aplikasi menghitung luas persegi")
    sisi = st.number_input("masukkan sisi persegi")
    if st.button("hitung luas persegi"):
        luas_persegi = sisi * sisi
        st.success(f"luas persegi adalah {luas_persegi}")
elif menu == "luas persegi panjang":
    st.image("https://cilacapklik.com/wp-content/uploads/2022/06/Rumus-Persegi-Panjang-768x432.png", width=400
    
    )

    st.subheader("aplikasi menghitung luas persegi panjang")
    panjang = st.number_input("masukkan panjang persegi panjang")
    lebar = st.number_input("masukkan lebar persegi panjang")
    if st.button("hitung luas persegi panjang"):
        luas_persegi_panjang = panjang * lebar
        st.success(f"luas persegi panjang adalah {luas_persegi_panjang}")

elif menu == "luas segitiga":
    st.image("https://i1.wp.com/saintif.com/wp-content/uploads/2020/07/Slide1-9.jpg?fit=1024%2C576&ssl=1" , width=400
             )

    st.subheader("aplikasi menghitung luas segitiga")
    alas = st.number_input("masukkan alas segitiga")
    tinggi = st.number_input("masukkan tinggi segitiga")
    if st.button("hitung luas segitiga"):
        luas_segitiga = 0.5 * alas * tinggi
        st.success(f"luas segitiga adalah {luas_segitiga}")
elif menu == "luas lingkaran":
    st.image("https://thumb.viva.co.id/media/frontend/thumbs3/2022/04/11/6253bd91b52f8-rumus-luas-lingkaran_665_374.jpg" , width=400
             )

    st.subheader("aplikasi menghitung luas lingkaran")
    phi = 3.14
    jari_jari = st.number_input("masukkan jari-jari lingkaran")
    if st.button("hitung luas lingkaran"):
        luas_lingkaran = phi * jari_jari * jari_jari
        st.success(f"luas lingkaran adalah {luas_lingkaran}")


