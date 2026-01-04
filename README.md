# 🎬 YouTube Video Downloader

YouTube videolarını indirip MP4 formatına dönüştüren, Streamlit tabanlı kullanıcı dostu web uygulaması.

---

## 🚀 Özellikler

- 🎬 YouTube'dan doğrudan video indirme
- 🔄 Otomatik MP4 formatına dönüştürme
- 👁️ Yerleşik video önizleme
- 📊 Dosya boyutu kontrolü ve uyarı sistemi
- 💾 Tek tıkla video indirme
- 🧹 Kolay dosya ve indirme yönetimi

---

## 🛠 Gereksinimler

- **Python 3.8+**
- **FFmpeg** (video dönüştürme için)

---

## 📦 Kurulum

### 1️⃣ Depoyu Klonlayın
```bash
git clone https://github.com/kullaniciadi/youtube-downloader.git
cd youtube-downloader
```

### 2️⃣ Sanal Ortam Oluşturun

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ FFmpeg Kurulumu

**Windows (PowerShell - Yönetici olarak):**
```powershell
winget install Gyan.FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt update && sudo apt install ffmpeg
```

**Kurulumu Doğrulayın:**
```bash
ffmpeg -version
```

### 4️⃣ Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

---

## ▶️ Kullanım

### Uygulamayı Başlatma
```bash
streamlit run index.py
```

Uygulama otomatik olarak tarayıcınızda açılacaktır:
```
http://localhost:8501
```

### Nasıl Kullanılır?

1. YouTube video URL'sini giriş kutusuna yapıştırın
2. **Download** butonuna tıklayın
3. Video indirme ve MP4 dönüştürme işlemini bekleyin
4. Uygulama içinden önizlemeyi izleyin (isteğe bağlı)
5. **Download Video** butonu ile dosyayı bilgisayarınıza indirin

---

## 🗂 Dosya Yapısı
```
youtube-downloader/
├── index.py              # Ana Streamlit uygulaması
├── requirements.txt      # Python bağımlılıkları
├── README.md             # Proje dokümantasyonu
├── .gitignore            # Git ignore kuralları
└── downloads/            # İndirilen videolar (otomatik oluşturulur)
```

---

## ⚙️ Yapılandırma

`index.py` dosyasındaki sabit değerleri düzenleyerek uygulamayı özelleştirebilirsiniz:
```python
DOWNLOAD_DIR = "downloads"              # Videoların indirileceği klasör
MAX_FILE_SIZE_WARNING_MB = 200         # Dosya boyutu uyarı limiti (MB)
```

---

## 🧯 Sorun Giderme

### FFmpeg Bulunamıyor Hatası

**Çözüm:**
1. FFmpeg'in kurulu olduğunu doğrulayın:
```bash
   ffmpeg -version
```
2. Kurulumdan sonra terminali kapatıp yeniden açın
3. Gerekirse bilgisayarı yeniden başlatın

### Video İndirme Başarısız

**Olası Nedenler:**
- İnternet bağlantısı sorunu
- Geçersiz YouTube URL'si
- VPN/Proxy kullanımı
- YouTube tarafından erişim engeli

**Çözüm:**
- İnternet bağlantınızı kontrol edin
- URL'nin doğru formatda olduğundan emin olun (`youtube.com` veya `youtu.be`)
- VPN/Proxy varsa devre dışı bırakın
- Farklı bir video URL'si deneyin

### Video Önizleme Çalışmıyor

**Çözüm:**
- Dosya boyutu 200 MB'dan büyükse tarayıcı oynatamayabilir
- "Download Video" butonunu kullanarak dosyayı indirin
- Yerel video oynatıcınızda açın (VLC, Windows Media Player, vb.)

### Dönüştürme Hatası

**Çözüm:**
- FFmpeg'in düzgün kurulu olduğundan emin olun
- Orijinal dosya yine de indirilebilir
- Farklı bir video formatı deneyin

---

## 📝 requirements.txt
```
streamlit>=1.28.0
yt-dlp>=2023.11.0
```

---

## 🔒 Güvenlik ve Gizlilik

- Tüm video işlemleri **yerel olarak** gerçekleştirilir
- Hiçbir veri üçüncü taraf sunuculara gönderilmez
- İndirilen dosyalar sadece sizin bilgisayarınızda saklanır

---

## ⚠️ Yasal Uyarı

Bu araç **yalnızca kişisel ve eğitim amaçlı kullanım** içindir.

- YouTube'un [Hizmet Koşullarına](https://www.youtube.com/t/terms) uymak kullanıcının sorumluluğundadır
- Telif hakkıyla korunan içeriği izinsiz indirmek yasadışıdır
- Bu aracı kullanarak tüm yasal sorumluluğu kabul etmiş olursunuz

---


## 🌟 Teşekkürler

Bu proje şu harika açık kaynak projelerle mümkün oldu:

- [Streamlit](https://streamlit.io/) - Web arayüzü
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube video indirme
- [FFmpeg](https://ffmpeg.org/) - Video dönüştürme

---
