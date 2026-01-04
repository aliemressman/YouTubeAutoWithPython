# YouTube Video Downloader

YouTube videolarını indirip MP4 formatına dönüştüren basit bir web uygulaması.

## Özellikler

- 🎬 YouTube'dan doğrudan video indirme
- 🔄 Otomatik MP4 dönüştürme
- 👁️ Yerleşik video önizlemesi
- 📊 Dosya boyutu kontrolü
- 💾 Tek tıkla indirme
- 🧹 Kolay dosya yönetimi

## Gereksinimler

- **FFmpeg** (video dönüştürme için)
- **Python 3.8+**

## Kurulum

### 1. Sanal Ortam Oluştur

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. FFmpeg Kur

**Windows (PowerShell - Yönetici):**
```powershell
winget install Gyan.FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

### 3. Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

## Kullanım

```bash
streamlit run index.py
```

Uygulama `http://localhost:8501` adresinde açılacak.

### Nasıl Kullanılır

1. YouTube URL'sini yapıştır
2. "Download" butonuna tıkla
3. Video indirilip dönüştürülmesini bekle
4. Önizlemesini izle
5. "Download Video" ile dosyayı indir

## Sorun Giderme

### FFmpeg bulunamıyor
- FFmpeg yüklü mü kontrol et: `ffmpeg -version`
- Yükleme sonrası terminali yeniden başlat

### İndirme başarısız
- İnternet bağlantınızı kontrol edin
- YouTube URL'sinin geçerli olduğunu doğrulayın
- VPN/proxy'yi devre dışı bırakmayı deneyin

### Tarayıcı uyumluluğu
- Dosyayı indir ve kendi oynatıcında aç
- Tarayıcı konsolunda hata mesajlarını kontrol et

## Dosya Yapısı

```
python_youtube_auto/
├── index.py           # Ana uygulama
├── requirements.txt   # Bağımlılıklar
├── README.md          # Bu dosya
└── downloads/         # İndirilen videolar
```

## Yasal Uyarı

⚠️ Bu araç kişisel kullanım içindir. YouTube koşullarına uymanız gerekir.

## Ayarlar

`index.py` dosyasında değiştirebileceğiniz ayarlar:

- `DOWNLOAD_DIR`: İndirme klasörü
- `MAX_FILE_SIZE_WARNING_MB`: Uyarı dosya boyutu (varsayılan: 200 MB)
