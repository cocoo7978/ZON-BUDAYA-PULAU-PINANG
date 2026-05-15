import streamlit as st
import base64
import os

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Zon Budaya Penang | Metaverse", layout="wide")

# Folder utama untuk imej
FOLDER_GAMBAR = "GAMBAR"

# --- 2. DATA TEMPAT MENARIK ---
DATA_TEMPAT = {
    "Fort Cornwallis": {
        "sejarah": "• Fort Cornwallis dibina oleh British pada tahun 1786 selepas ketibaan Kapten Francis Light di Pulau Pinang.\n• Kubu ini merupakan kubu pertahanan pertama British di Pulau Pinang dan antara bangunan kolonial tertua di Malaysia.\n• Pada awalnya, kubu ini dibina menggunakan kayu sebelum ditukar kepada binaan batu untuk mengukuhkan pertahanan.",
        "tahun": "• 1786\n• Era kolonial British",
        "budaya": "• Lakonan semula sejarah British\n• Persembahan tarian tradisional\n• Festival warisan dan acara kebudayaan\n• Pameran sejarah dan aktiviti pelancongan\n• Struktur meriam dan kubu bersejarah British",
        "kegunaan": "• Tapak pelancongan sejarah\n• Tempat acara budaya dan warisan\n• Lokasi pendidikan sejarah\n• Kawasan lawatan pelancong tempatan dan luar negara",
        "fail_asal": "Fort Cornwallis",
        "maps": "https://www.google.com/maps/search/Fort+Cornwallis+Penang"
    },
    "St. George's Church": {
        "sejarah": "• St. George's Church dibina pada tahun 1818 dan merupakan gereja Anglican tertua di Asia Tenggara.\n• Gereja ini dibina oleh British untuk dijadikan pusat ibadah komuniti Kristian semasa zaman kolonial di George Town.\n• Reka bentuk bangunan ini berasaskan seni bina Neoklasik yang terkenal pada ketika itu.",
        "tahun": "• 1818\n• Era kolonial British",
        "budaya": "• Upacara keagamaan Kristian\n• Sambutan perayaan seperti Krismas dan Easter\n• Seni bina kolonial British gaya Neoklasik\n• Aktiviti komuniti dan warisan gereja lama",
        "kegunaan": "• Tempat ibadah masyarakat Kristian\n• Tapak pelancongan sejarah dan warisan\n• Lokasi pendidikan dan budaya",
        "fail_asal": "St. George's Church",
        "maps": "https://www.google.com/maps/search/St.+George's+Church+Penang"
    },
    "Penang Town Hall": {
        "sejarah": "• Penang Town Hall dibina pada sekitar tahun 1880-an semasa pemerintahan British di George Town.\n• Bangunan ini digunakan sebagai tempat rasmi untuk majlis sosial, perjumpaan dan acara penting bagi golongan pentadbiran kolonial.\n• Ia merupakan antara bangunan kolonial yang paling menonjol dengan seni bina gaya Neoklasik.",
        "tahun": "• Sekitar tahun 1880-an\n• Era kolonial British",
        "budaya": "• Majlis sosial dan tarian pada zaman British\n• Acara kebudayaan dan warisan\n• Seni bina kolonial gaya Neoklasik\n• Aktiviti pelancongan dan fotografi warisan",
        "kegunaan": "• Lokasi acara rasmi dan kebudayaan\n• Tapak pelancongan sejarah\n• Tempat lawatan dan fotografi",
        "fail_asal": "Penang Town Hall",
        "maps": "https://www.google.com/maps/search/Penang+Town+Hall"
    },
    "Armenian Street": {
        "sejarah": "• Armenian Street merupakan salah satu jalan warisan yang paling terkenal di George Town dan telah berkembang sejak abad ke-19.\n• Nama jalan ini diambil sempena komuniti Armenia yang pernah menetap di sini. Ia juga pernah menjadi kawasan perdagangan dan penempatan pelbagai komuniti termasuk masyarakat Cina dan India.",
        "tahun": "• Abad ke-19\n• Era kolonial British",
        "budaya": "• Seni jalanan dan mural terkenal\n• Aktiviti seni dan budaya kreatif\n• Kedai warisan, kafe dan kraftangan\n• Perayaan tradisional masyarakat tempatan",
        "kegunaan": "• Kawasan pelancongan dan fotografi\n• Lokasi seni jalanan dan budaya moden\n• Tapak warisan dunia UNESCO",
        "fail_asal": "Armenian Street",
        "maps": "https://www.google.com/maps/search/Armenian+Street+Penang"
    },
    "Cheong Fatt Tze Mansion": {
        "sejarah": "• Cheong Fatt Tze Mansion dibina pada sekitar tahun 1890-an oleh Cheong Fatt Tze, seorang jutawan dan tokoh korporat Cina yang berpengaruh.\n• Bangunan ini dikenali sebagai “Blue Mansion” kerana warna birunya yang unik dan merupakan contoh terbaik seni bina kediaman Cina pada zaman tersebut.",
        "tahun": "• 1890-an\n• Era kolonial British",
        "budaya": "• Seni bina Cina tradisional dan kolonial Barat\n• Budaya Peranakan dan komuniti Cina\n• Rekaan berasaskan prinsip Feng Shui\n• Warisan sejarah tokoh korporat Cina",
        "kegunaan": "• Hotel butik warisan\n• Tapak pelancongan sejarah\n• Lokasi penggambaran filem dan acara rasmi",
        "fail_asal": "Cheong Fatt Tze Mansion",
        "maps": "https://www.google.com/maps/search/Cheong+Fatt+Tze+Mansion"
    },
    "Pinang Peranakan Mansion": {
        "sejarah": "• Pinang Peranakan Mansion merupakan sebuah rumah agam mewah yang dibina pada akhir abad ke-19 oleh Chung Keng Quee.\n• Bangunan ini kini dijadikan muzium untuk menggambarkan gaya hidup golongan Baba Nyonya yang kaya pada zaman dahulu serta mempamerkan ribuan artifak warisan Peranakan.",
        "tahun": "• Akhir abad ke-19\n• Era kolonial British",
        "budaya": "• Budaya Baba Nyonya dan Peranakan\n• Gabungan budaya Cina, Melayu dan Eropah\n• Pameran pakaian, barangan kemas dan perabot tradisional\n• Seni bina rumah agam Cina yang unik",
        "kegunaan": "• Muzium warisan Peranakan\n• Tapak pelancongan budaya\n• Lokasi pendidikan warisan",
        "fail_asal": "Pinang Peranakan Mansion",
        "maps": "https://www.google.com/maps/search/Pinang+Peranakan+Mansion"
    },
    "Clan Jetties of Penang": {
        "sejarah": "• Clan Jetties atau Jeti Syeikh mula dibina sekitar abad ke-19 oleh masyarakat Cina yang berhijrah ke Pulau Pinang untuk bekerja di pelabuhan.\n• Setiap jeti didiami oleh keluarga daripada klan tertentu seperti Chew Jetty, Lim Jetty dan Tan Jetty, yang mengekalkan tradisi kehidupan di atas air.",
        "tahun": "• Abad ke-19\n• Era kolonial British",
        "budaya": "• Kehidupan komuniti Cina atas air\n• Aktiviti nelayan dan perniagaan kecil\n• Sambutan perayaan masyarakat Cina\n• Tradisi kekeluargaan mengikut klan",
        "kegunaan": "• Kawasan penempatan penduduk\n• Tapak pelancongan budaya\n• Lokasi fotografi warisan",
        "fail_asal": "Clan Jetties of Penang",
        "maps": "https://www.google.com/maps/search/Clan+Jetties+of+Penang"
    },
    "Leong San Tong Khoo Kongsi": {
        "sejarah": "• Leong San Tong Khoo Kongsi dibina oleh masyarakat klan Khoo pada sekitar abad ke-19 di George Town.\n• Ia merupakan salah satu rumah klan yang paling megah di Malaysia, berfungsi sebagai pusat pertemuan dan simbol perpaduan komuniti Cina klan Khoo.",
        "tahun": "• Abad ke-19\n• Era kolonial British",
        "budaya": "• Upacara sembahyang masyarakat Cina\n• Seni bina klasik Cina dengan ukiran halus\n• Sejarah klan dan silsilah keluarga\n• Persembahan kebudayaan tradisional",
        "kegunaan": "• Tapak pelancongan budaya dan sejarah\n• Pusat pertemuan komuniti klan Khoo\n• Lokasi pendidikan warisan",
        "fail_asal": "Leong San Tong Khoo Kongsi",
        "maps": "https://www.google.com/maps/search/Khoo+Kongsi+Penang"
    },
    "Penang State Museum": {
        "sejarah": "• Muzium Negeri Pulau Pinang ditubuhkan pada tahun 1965 untuk memelihara dan mempamerkan sejarah serta warisan budaya negeri.\n• Bangunan muzium ini asalnya merupakan sebuah sekolah (Penang Free School) yang dibina pada tahun 1817 sebelum diubah suai menjadi muzium.",
        "tahun": "• 1965 (Sebagai muzium)\n• Era selepas kemerdekaan Malaysia",
        "budaya": "• Budaya Melayu, Cina, India dan Peranakan\n• Pameran pakaian tradisional dan artifak lama\n• Sejarah perkembangan Pulau Pinang\n• Koleksi gambar bersejarah dan seni visual",
        "kegunaan": "• Muzium sejarah dan warisan negeri\n• Pusat rujukan sejarah\n• Lokasi pendidikan dan pelancongan",
        "fail_asal": "Penang State Museum",
        "maps": "https://www.google.com/maps/search/Penang+State+Museum"
    },
    "Kapitan Keling Mosque": {
        "sejarah": "• Masjid Kapitan Keling dibina sekitar tahun 1801 oleh komuniti India Muslim di George Town.\n• Nama masjid ini diambil daripada gelaran ketua masyarakat India Muslim pada masa itu, iaitu \"Kapitan Keling\". Ia merupakan salah satu masjid tertua dan tercantik di Pulau Pinang.",
        "tahun": "• 1801\n• Era kolonial British",
        "budaya": "• Budaya masyarakat India Muslim\n• Seni bina gabungan Islam, Mughal dan kolonial\n• Aktiviti keagamaan dan kemasyarakatan\n• Warisan Islam di George Town",
        "kegunaan": "• Tempat ibadah umat Islam\n• Tapak pelancongan warisan\n• Lokasi pendidikan agama",
        "fail_asal": "Kapitan Keling Mosque",
        "maps": "https://www.google.com/maps/search/Kapitan+Keling+Mosque"
    },
    "Snake Temple": {
        "sejarah": "• Snake Temple atau Tokong Ular dibina sekitar tahun 1850 untuk menghormati sami Buddha Chor Soo Kong yang dipercayai mempunyai kuasa penyembuhan.\n• Tokong ini terkenal kerana mengikut legenda, ular-ular hidup mula datang dan berlindung di sini selepas tokong siap dibina.",
        "tahun": "• 1850\n• Era kolonial British",
        "budaya": "• Budaya dan kepercayaan masyarakat Cina\n• Kepercayaan terhadap simbol ular\n• Upacara keagamaan masyarakat Buddha\n• Legenda dan mitos tempatan",
        "kegunaan": "• Tempat ibadah masyarakat Cina\n• Tarikan pelancongan unik\n• Lokasi pameran ular",
        "fail_asal": "Snake Temple",
        "maps": "https://www.google.com/maps/search/Snake+Temple+Penang"
    },
    "Wat Chaiyamangalaram": {
        "sejarah": "• Wat Chaiyamangalaram merupakan sebuah tokong Siam yang dibina pada tahun 1845 di George Town.\n• Tokong ini terkenal dengan patung Buddha berbaring yang sangat besar, yang merupakan antara yang terbesar di dunia, melambangkan pengaruh budaya Siam yang kuat di Pulau Pinang.",
        "tahun": "• 1845\n• Era kolonial British",
        "budaya": "• Budaya masyarakat Siam dan Buddha Thai\n• Sambutan perayaan Songkran dan Loy Krathong\n• Seni bina tokong Siam yang berwarna-warni\n• Tradisi keagamaan masyarakat Buddha",
        "kegunaan": "• Tempat ibadah masyarakat Buddha\n• Tarikan pelancongan budaya\n• Lokasi pendidikan agama dan warisan",
        "fail_asal": "Wat Chaiyamangalaram",
        "maps": "https://www.google.com/maps/search/Wat+Chaiyamangalaram"
    },
    "Kek Lok Si Temple": {
        "sejarah": "• Tokong Kek Lok Si mula dibina pada tahun 1890 dan merupakan antara kuil Buddha yang paling besar di Asia Tenggara.\n• Terletak di atas bukit di Air Itam, tokong ini mempunyai pagoda yang menggabungkan gaya seni bina Cina, Siam dan Burma.",
        "tahun": "• 1890\n• Era kolonial British",
        "budaya": "• Budaya masyarakat Buddha Cina\n• Festival tanglung dan Tahun Baru Cina\n• Seni bina gabungan pelbagai negara\n• Upacara keagamaan dan meditasi",
        "kegunaan": "• Tempat ibadah masyarakat Buddha\n• Destinasi pelancongan utama\n• Lokasi festival keagamaan",
        "fail_asal": "Kek Lok Si Temple",
        "maps": "https://www.google.com/maps/search/Kek+Lok+Si+Temple"
    },
    "Rumah P. Ramlee": {
        "sejarah": "• Rumah P. Ramlee merupakan rumah kelahiran seniman agung Malaysia, Tan Sri P. Ramlee yang dibina pada tahun 1929.\n• Rumah kayu tradisional ini dipelihara oleh Arkib Negara untuk mengenang jasa dan sumbangan beliau dalam bidang seni muzik serta filem Melayu.",
        "tahun": "• 1929\n• Era sebelum kemerdekaan Tanah Melayu",
        "budaya": "• Seni muzik dan filem Melayu klasik\n• Warisan seni dan perfileman Malaysia\n• Budaya kehidupan masyarakat Melayu lama\n• Kehidupan dan sejarah P. Ramlee",
        "kegunaan": "• Muzium dan rumah memorial\n• Tapak pelancongan sejarah seni\n• Lokasi pendidikan warisan seni",
        "fail_asal": "Rumah P. Ramlee",
        "maps": "https://www.google.com/maps/search/Rumah+P.+Ramlee"
    },
    "Little India Penang": {
        "sejarah": "• Little India di George Town telah berkembang sejak abad ke-19 apabila masyarakat India mula menetap dan berniaga di kawasan ini.\n• Kawasan ini merupakan pusat perdagangan yang sibuk, mengekalkan suasana tradisional India dengan kedai rempah, tekstil dan restoran yang ikonik.",
        "tahun": "• Abad ke-19\n• Era kolonial British",
        "budaya": "• Muzik Bollywood dan budaya India tradisional\n• Sambutan perayaan Deepavali dan Thaipusam\n• Warisan masakan India\n• Aktiviti perdagangan barangan tradisional India",
        "kegunaan": "• Kawasan perniagaan dan pelancongan\n• Hub kebudayaan masyarakat India\n• Lokasi makanan tradisional",
        "fail_asal": "Little India Penang",
        "maps": "https://www.google.com/maps/search/Little+India+Penang"
    },
    "Balik Pulau": {
        "sejarah": "• Balik Pulau merupakan sebuah kawasan tradisional di bahagian barat Pulau Pinang yang terkenal dengan suasana kampung yang tenang.\n• Kawasan ini telah berkembang sejak abad ke-19 sebagai penempatan penduduk yang menjalankan aktiviti pertanian dan menangkap ikan.",
        "tahun": "• Abad ke-19\n• Era penempatan awal Pulau Pinang",
        "budaya": "• Kehidupan kampung tradisional\n• Aktiviti pertanian seperti kebun durian dan pala\n• Budaya masyarakat Melayu luar bandar\n• Seni kraf tangan dan makanan kampung",
        "kegunaan": "• Kawasan agro-pelancongan\n• Destinasi pelancongan alam semula jadi\n• Pusat hasil pertanian tempatan",
        "fail_asal": "Balik Pulau",
        "maps": "https://www.google.com/maps/search/Balik+Pulau"
    },
    "Pulau Betong": {
        "sejarah": "• Pulau Betong merupakan sebuah perkampungan nelayan tradisional yang terletak di bahagian barat daya Pulau Pinang.\n• Kawasan ini telah lama menjadi pusat aktiviti menangkap ikan dan terkenal dengan hasil laut yang segar serta suasana desa yang asli.",
        "tahun": "• Abad ke-19\n• Era penempatan kampung tradisional",
        "budaya": "• Kehidupan masyarakat nelayan\n• Aktiviti jualan hasil laut segar\n• Budaya masyarakat pesisir pantai\n• Suasana perkampungan tradisional",
        "kegunaan": "• Kawasan pelancongan santai\n• Pusat bekalan hasil laut\n• Destinasi makanan laut segar",
        "fail_asal": "Pulau Betong",
        "maps": "https://www.google.com/maps/search/Pulau+Betong"
    },
    "Bukit Bendera": {
        "sejarah": "• Bukit Bendera (Penang Hill) telah dikenali sejak akhir abad ke-18 sebagai kawasan rehat bagi pegawai British untuk melarikan diri daripada cuaca panas.\n• Sistem kereta api funikular yang dibina pada tahun 1923 menjadikannya salah satu destinasi tanah tinggi yang paling ikonik di Asia Tenggara.",
        "tahun": "• Akhir abad ke-18\n• Era kolonial British",
        "budaya": "• Warisan kolonial British\n• Seni bina banglo lama gaya Eropah\n• Hubungan sejarah antara British dan masyarakat tempatan\n• Kepelbagaian flora dan fauna",
        "kegunaan": "• Destinasi pelancongan utama\n• Kawasan rekreasi tanah tinggi\n• Tapak pendidikan alam sekitar",
        "fail_asal": "Bukit Bendera",
        "maps": "https://www.google.com/maps/search/Bukit+Bendera+Penang"
    },
    "Tropical Spice Garden": {
        "sejarah": "• Tropical Spice Garden dibuka pada tahun 2003 di kawasan bekas ladang getah di Teluk Bahang.\n• Ia dibangunkan untuk memperkenalkan kepelbagaian rempah dan herba tropika yang pernah menjadi komoditi perdagangan penting di Pulau Pinang.",
        "tahun": "• 2003\n• Era pelancongan moden",
        "budaya": "• Penggunaan rempah dalam masakan tempatan\n• Sejarah perdagangan rempah di Asia\n• Pengetahuan tentang herba tradisional\n• Budaya ekopelancongan",
        "kegunaan": "• Destinasi ekopelancongan\n• Pusat pendidikan botani\n• Lokasi aktiviti luar dan santai",
        "fail_asal": "Tropical Spice Garden",
        "maps": "https://www.google.com/maps/search/Tropical+Spice+Garden+Penang"
    },
    "Batu Ferringhi": {
        "sejarah": "• Batu Ferringhi merupakan kawasan pantai yang telah dikenali sejak zaman kolonial sebagai tempat perhentian kapal dan perkampungan nelayan.\n• Kini, ia telah berkembang menjadi pusat pelancongan pantai yang paling popular di Pulau Pinang dengan deretan hotel antarabangsa.",
        "tahun": "• Abad ke-19\n• Era kolonial British",
        "budaya": "• Kehidupan masyarakat pesisir pantai\n• Pasar malam (Night Market) Batu Ferringhi\n• Aktiviti sukan air dan rekreasi pantai\n• Gabungan budaya tempatan dan pelancongan global",
        "kegunaan": "• Destinasi pelancongan pantai\n• Kawasan perhotelan dan resort\n• Hub aktiviti rekreasi dan beli-belah malam",
        "fail_asal": "Batu Ferringhi",
        "maps": "https://www.google.com/maps/search/Batu+Ferringhi"
    },
    "Penang War Museum": {
        "sejarah": "• Muzium Perang Pulau Pinang asalnya merupakan sebuah kubu pertahanan yang dibina oleh British pada tahun 1930-an untuk mempertahankan pulau daripada serangan laut.\n• Semasa Perang Dunia Kedua, kubu ini telah jatuh ke tangan tentera Jepun dan digunakan sebagai kem tahanan serta pusat operasi.",
        "tahun": "• 1930-an\n• Era Perang Dunia Kedua",
        "budaya": "• Sejarah ketenteraan dan peperangan\n• Kesan peninggalan zaman pendudukan Jepun\n• Kehidupan tentera di dalam kubu\n• Dokumentasi sejarah peperangan di Malaya",
        "kegunaan": "• Muzium sejarah perang\n• Tapak pelancongan sejarah gelap (dark tourism)\n• Lokasi pendidikan sejarah negara",
        "fail_asal": "Penang War Museum",
        "maps": "https://www.google.com/maps/search/Penang+War+Museum"
    },
    "Hameediyah Restaurant": {
        "sejarah": "• Restoran Hameediyah mula beroperasi pada tahun 1907 di George Town dan merupakan restoran nasi kandar yang paling lama beroperasi di Malaysia.\n• Diasaskan oleh keluarga India Muslim yang membawa tradisi masakan rempah ratus dari India ke Pulau Pinang.",
        "tahun": "• 1907\n• Era kolonial British",
        "budaya": "• Budaya makanan nasi kandar\n• Warisan masakan India Muslim\n• Tradisi masakan turun-temurun\n• Ikon kulinari Pulau Pinang",
        "kegunaan": "• Restoran ikonik Pulau Pinang\n• Tarikan pelancongan makanan\n• Pusat masakan nasi kandar tradisional",
        "fail_asal": "Hameediyah Restaurant",
        "maps": "https://www.google.com/maps/search/Hameediyah+Restaurant+Penang"
    },
    "Asam Laksa": {
        "sejarah": "• Asam Laksa merupakan makanan tradisional yang sangat terkenal di Pulau Pinang. Hidangan ini berkembang hasil gabungan pengaruh budaya Melayu dan Peranakan, dengan penggunaan bahan seperti ikan, asam jawa, daun kesum dan bunga kantan yang memberi rasa masam serta aroma yang unik.",
        "tahun": "• Telah terkenal sejak dahulu dalam masyarakat tempatan\n• Berkembang bersama budaya Peranakan di Pulau Pinang",
        "budaya": "• Warisan makanan Melayu dan Peranakan\n• Budaya makanan jalanan Pulau Pinang\n• Penggunaan rempah dan herba tempatan\n• Hidangan tradisional masyarakat setempat",
        "kegunaan": "• Makanan ikonik Pulau Pinang\n• Tarikan pelancongan makanan\n• Dijual di gerai dan restoran tempatan\n• Hidangan popular dalam kalangan penduduk dan pelancong",
        "fail_asal": "Asam Laksa",
        "maps": "https://www.google.com/maps/search/Best+Asam+Laksa+Penang"
    },
    "Char Koay Teow": {
        "sejarah": "• Char Kway Teow merupakan hidangan mi goreng yang terkenal di Pulau Pinang dan mula popular dalam kalangan masyarakat Cina pada awal abad ke-20. Pada mulanya, makanan ini dikenali sebagai hidangan yang ringkas dan mengenyangkan untuk golongan pekerja dan penjaja di kawasan bandar dan pelabuhan.",
        "tahun": "• Awal abad ke-20\n• Era perkembangan perdagangan di Pulau Pinang",
        "budaya": "• Budaya makanan jalanan Pulau Pinang\n• Pengaruh masakan masyarakat Cina\n• Teknik masakan menggunakan api besar dan wok\n• Aktiviti penjaja dan gerai makanan tempatan",
        "kegunaan": "• Makanan popular di Pulau Pinang\n• Tarikan pelancongan makanan\n• Dijual di gerai dan restoran tempatan\n• Hidangan kegemaran antarabangsa",
        "fail_asal": "Char Koay Teow",
        "maps": "https://www.google.com/maps/search/Best+Char+Koay+Teow+Penang"
    }
}

# --- 3. FUNGSI PEMBANTU ---
def cari_imej(nama_fail_tanpa_ext):
    extensions = ['.jpeg', '.jpg', '.JPG', '.png']
    for folder in ["", FOLDER_GAMBAR]:
        for ext in extensions:
            path = os.path.join(folder, nama_fail_tanpa_ext + ext)
            if os.path.exists(path):
                return path
    return None

@st.cache_resource
def get_base64_image(image_path):
    if image_path and os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode()
            ext = image_path.split('.')[-1].lower()
            return f"data:image/{ext};base64,{encoded}"
    return ""

# --- 4. CSS TEMA METAVERSE ---
hero_bg_path = cari_imej('BACKGROUND HERO SECTION (2)')
hero_bg_base64 = get_base64_image(hero_bg_path)

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;700&family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;600;700&display=swap');
    
    .stApp {{
        background-color: #05070a;
        background-image: radial-gradient(rgba(0, 242, 255, 0.08) 1.5px, transparent 1.5px);
        background-size: 50px 50px;
        font-family: 'Poppins', sans-serif;
    }}

    .hero-box {{
        position: relative;
        height: 420px;
        border-radius: 25px;
        background-image: linear-gradient(to bottom, rgba(0,0,0,0.3), rgba(5,7,10,0.9)), url("{hero_bg_base64}");
        background-size: cover;
        background-position: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        border: 2px solid rgba(0, 242, 255, 0.4);
        box-shadow: 0 0 50px rgba(0, 242, 255, 0.15);
        margin-bottom: 40px;
        overflow: hidden;
    }}

    .hero-title {{
        color: #ffffff;
        font-family: 'Orbitron', sans-serif;
        font-size: clamp(1.8rem, 5vw, 3.8rem);
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 4px;
        text-shadow: 0 0 25px rgba(0, 242, 255, 0.8);
        margin: 0;
        text-align: center;
        padding: 0 20px;
    }}

    .hero-subtitle {{
        color: #00f2ff;
        font-family: 'Rajdhani', sans-serif;
        font-size: clamp(1rem, 2vw, 1.6rem);
        font-weight: 700;
        letter-spacing: 6px;
        text-transform: uppercase;
        margin-top: 10px;
        opacity: 0.9;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }}

    .intro-card {{
        background: rgba(10, 20, 30, 0.6);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(0, 242, 255, 0.2);
        border-radius: 20px;
        padding: 35px;
        margin-bottom: 50px;
        box-shadow: inset 0 0 20px rgba(0, 242, 255, 0.05);
    }}

    .intro-text {{
        color: #e0e0e0;
        font-family: 'Poppins', sans-serif;
        font-size: 1.15rem;
        line-height: 1.8;
        text-align: center;
        max-width: 1000px;
        margin: 0 auto;
    }}

    .intro-highlight {{
        color: #00f2ff;
        font-weight: 700;
        text-shadow: 0 0 10px rgba(0, 242, 255, 0.3);
    }}

    .intro-divider {{
        height: 2px;
        background: linear-gradient(90deg, transparent, #00f2ff, transparent);
        width: 60%;
        margin: 25px auto;
        opacity: 0.4;
    }}

    .glass-card {{
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 15px;
        transition: all 0.4s ease;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }}

    .glass-card:hover {{
        transform: translateY(-12px);
        background: rgba(0, 242, 255, 0.08);
        border: 1px solid #00f2ff;
        box-shadow: 0 0 30px rgba(0, 242, 255, 0.3);
    }}

    .img-frame {{
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.1);
    }}

    .place-text {{ 
        font-weight: 700; color: #00f2ff; 
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase; letter-spacing: 1.2px;
        font-size: 0.9rem; margin: 15px 0;
    }}

    @keyframes pageIn {{
        0% {{ opacity: 0; transform: translateY(30px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}

    .detail-wrapper {{
        animation: pageIn 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .detail-box {{ 
        background: rgba(5, 10, 15, 0.9);
        padding: 40px; border-radius: 30px; 
        border: 1px solid rgba(0, 242, 255, 0.3);
        box-shadow: 0 0 60px rgba(0, 242, 255, 0.1);
    }}

    .data-title {{
        color: #00f2ff; font-family: 'Orbitron', sans-serif; font-size: 1.3rem;
        margin-top: 35px; border-left: 4px solid #ff00ff; padding-left: 15px;
        text-transform: uppercase; letter-spacing: 2px;
    }}
    
    .point-text {{
        padding: 15px 0; color: #d0d0d0; font-size: 1.2rem; font-family: 'Rajdhani', sans-serif;
        font-weight: 500; line-height: 1.6;
        white-space: pre-line; /* MEMASTIKAN POIN DIPAPARKAN SECARA MENEGAK */
    }}

    div.stButton > button {{
        background: transparent !important;
        border: 1px solid #00f2ff !important;
        color: #00f2ff !important;
        font-family: 'Orbitron', sans-serif !important;
        border-radius: 10px !important;
        transition: 0.4s !important;
    }}
    
    div.stButton > button:hover {{
        background: #00f2ff !important;
        color: #000 !important;
        box-shadow: 0 0 20px #00f2ff;
    }}

    .gps-nav-btn {{
        display: block; width: 100%; background: linear-gradient(90deg, #7000ff, #00f2ff);
        color: white !important; padding: 18px; border-radius: 15px;
        font-family: 'Orbitron', sans-serif; text-decoration: none; text-align: center;
        font-size: 1.2rem; font-weight: 700; margin-top: 30px;
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 10px; background-color: transparent;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        padding: 10px 25px;
        border-radius: 10px 10px 0 0;
        color: #888;
        font-family: 'Orbitron', sans-serif;
    }}
    .stTabs [aria-selected="true"] {{
        background-color: rgba(0, 242, 255, 0.1) !important;
        border-color: #00f2ff !important;
        color: #00f2ff !important;
    }}
</style>
""", unsafe_allow_html=True)

# --- 5. KOMPONEN UI ---
def place_card_clickable(name):
    path_fail = cari_imej(DATA_TEMPAT[name]['fail_asal'])
    img_b64 = get_base64_image(path_fail)
    
    st.markdown(f"""
    <div class="glass-card">
        <div class="place-text">{name}</div>
        <img src="{img_b64}" class="img-frame">
    """, unsafe_allow_html=True)
    
    if st.button(f"🏛️ Teroka Warisan", key=f"btn_{name}", use_container_width=True):
        st.query_params["place"] = name
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

def paparkan_halaman_detail(nama):
    data = DATA_TEMPAT.get(nama)
    st.markdown('<div class="detail-wrapper">', unsafe_allow_html=True)
    
    if st.button("⬅️ KEMBALI KE HUB UTAMA"):
        st.query_params.clear()
        st.rerun()
    
    if data:
        st.markdown(f"<h1 style='color:#00f2ff; text-align:center; font-size:3.2rem; font-family:Orbitron; margin: 30px 0;'>{nama}</h1>", unsafe_allow_html=True)
        
        path_fail = cari_imej(data['fail_asal'])
        col1, col2, col3 = st.columns([1, 5, 1])
        with col2:
            st.image(path_fail, use_container_width=True)
            
        st.markdown("<div class='detail-box'>", unsafe_allow_html=True)
        
        cols = st.columns(2)
        with cols[0]:
            st.markdown(f"<div class='data-title'>📜 SEJARAH SISTEM</div><div class='point-text'>{data['sejarah']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='data-title'>🌍 DATA BUDAYA</div><div class='point-text'>{data['budaya']}</div>", unsafe_allow_html=True)
        with cols[1]:
            st.markdown(f"<div class='data-title'>🗓️ ERA MASA</div><div class='point-text'>{data['tahun']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='data-title'>🏛️ KEGUNAAN MODEN</div><div class='point-text'>{data['kegunaan']}</div>", unsafe_allow_html=True)
        
        st.markdown(f'<a href="{data["maps"]}" target="_blank" class="gps-nav-btn">📍 HUBUNGKAN KOORDINAT GPS</a>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# --- 6. LOGIK UTAMA ---
qp = st.query_params
if "place" in qp:
    paparkan_halaman_detail(qp["place"])
else:
    st.markdown(f"""
    <div class="hero-box">
        <h1 class="hero-title">ZON BUDAYA PULAU PINANG</h1>
        <div class="hero-subtitle">Where Heritage Meets the Future</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="intro-card">
        <div class="intro-text">
            Pulau Pinang merupakan antara negeri pelancongan yang terkenal di Malaysia kerana mempunyai pelbagai 
            <span class="intro-highlight">tempat bersejarah, budaya masyarakat berbilang kaum dan makanan tradisional yang unik.</span> 
            George Town juga telah diiktiraf sebagai Tapak Warisan Dunia UNESCO kerana masih mengekalkan bangunan lama 
            dan seni bina kolonial yang ikonik.
            <div class="intro-divider"></div>
            Dalam portal Metaverse ini, lokasi telah diklasifikasikan kepada <span class="intro-highlight">5 Zon Utama</span> 
            untuk memudahkan navigasi digital anda meneroka khazanah warisan Pulau Pinang secara sistematik.
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏰 UNESCO", "🕌 AGAMA", "🎨 SENI", "🌿 ALAM", "🍜 MAKANAN"])

    def render_grid(items, cols=3):
        columns = st.columns(cols)
        for i, item in enumerate(items):
            with columns[i % cols]:
                place_card_clickable(item)

    with tab1:
        render_grid(["Fort Cornwallis", "Armenian Street", "Clan Jetties of Penang", "St. George's Church", "Cheong Fatt Tze Mansion", "Leong San Tong Khoo Kongsi", "Penang Town Hall", "Pinang Peranakan Mansion", "Penang State Museum"])

    with tab2:
        render_grid(["Kapitan Keling Mosque", "Snake Temple", "Wat Chaiyamangalaram", "Kek Lok Si Temple"], 2)

    with tab3:
        render_grid(["Rumah P. Ramlee", "Little India Penang"], 2)

    with tab4:
        render_grid(["Balik Pulau", "Pulau Betong", "Bukit Bendera", "Tropical Spice Garden", "Batu Ferringhi", "Penang War Museum"])

    with tab5:
        render_grid(["Hameediyah Restaurant", "Asam Laksa", "Char Koay Teow"])