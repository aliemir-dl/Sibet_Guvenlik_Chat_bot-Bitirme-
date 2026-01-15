🛡️ AI Security Assistant (CyberGuard)
TÜBİTAK 2209-A Üniversite Öğrencileri Araştırma Projeleri Destekleme Programı kapsamında geliştirilmiştir.

📖 Proje HakkındaAI Security Assistant, yazılım geliştirme süreçlerinde ortaya çıkan güvenlik açıklarını ve gereksinimlerini analiz eden, bunları OWASP, NIST ve ISO 27001 gibi uluslararası standartlarla eşleştiren ve geliştiricilere eyleme geçirilebilir çözüm planları sunan yerel tabanlı (on-premise) bir yapay zeka sistemidir.

Bu proje, bulut tabanlı LLM'lerin yarattığı veri gizliliği endişelerini ortadan kaldırmak amacıyla tamamen yerel donanım üzerinde çalışacak şekilde tasarlanmıştır. RAG (Retrieval-Augmented Generation) mimarisi sayesinde, model halüsinasyon görmeden güncel NVD (National Vulnerability Database) verilerine dayanarak analiz yapar.




🏗️ Sistem MimarisiSistem, kullanıcıdan alınan girdiyi işleyerek bir bilgi hattı (pipeline) üzerinden geçirir. Aşağıdaki diyagram, verinin akışını ve bileşenlerin etkileşimini göstermektedir.


Kod snippet'i
graph TD
    User[👤 Kullanıcı / Geliştirici] -->|Soru & Kod Bloğu| Frontend[🖥️ Streamlit Frontend]
    Frontend -->|HTTP POST| API[⚙️ FastAPI Backend]
    
    subgraph "Knowledge Processing Unit"
        API -->|1. Bağlam Sorgusu| RAG[🔍 RAG Engine]
        RAG -->|2. Semantik Arama| VectorDB[(🗄️ ChromaDB / NVD Data)]
        VectorDB -->|3. Benzer CVE Kayıtları| RAG
    end
    
    subgraph "Generative AI Core"
        RAG -->|4. Zenginleştirilmiş Prompt| LLM[🧠 Local LLM (Ollama/Llama-3)]
        LLM -->|5. Güvenlik Analizi & Çözüm| API
    end
    
    API -->|6. Yapılandırılmış Yanıt| Frontend
    Frontend -->|7. Rapor & Görselleştirme| User


📂 Proje Dosya Yapısı

Proje, modülerlik ve "Separation of Concerns" (İlgi Alanlarının Ayrımı) prensibine uygun olarak tasarlanmıştır.PlaintextAI-Security-Assistant/
├── backend/                  # Uygulama mantığı ve API sunucusu
│   ├── main.py               # FastAPI giriş noktası (Endpoints)
│   ├── rag_engine.py         # RAG mantığı ve Vektör DB sorguları
│   ├── data_manager.py       # NVD veri işleme modülleri
│   └── models.py             # Pydantic veri modelleri
│
├── frontend/                 # Kullanıcı Arayüzü
│   ├── app.py                # Streamlit ana uygulaması
│   └── assets/               # CSS, Logo ve görsel dosyalar
│
├── data/                     # Veri Depolama Alanı (Git-ignore edilmeli)
│   ├── vectordb/             # ChromaDB yerel dosyaları
│   └── raw_nvd/              # İndirilen ham JSON dosyaları
│
├── scripts/                  # Kurulum ve Bakım Scriptleri
│   └── setup_db.py           # İLK KURULUM: Veri tabanını kuran script
│
├── config/                   # Ayar Dosyaları
│   └── settings.py           # Portlar, Model adları, API Keyler
│
├── requirements.txt          # Python bağımlılıkları
└── README.md                 # Proje dokümantasyonu

🚀 Kurulum RehberiProjeyi yerel ortamınızda ayağa kaldırmak için aşağıdaki adımları sırasıyla uygulayın.

1. Ön Gereksinimler

Python 3.10 veya üzeri
Ollama: Ollama.com adresinden indirin ve kurun.
Git: Versiyon kontrolü için.

2. Projeyi Klonlama
Bash:
git clone https://github.com/kullaniciadi/AI-Security-Assistant.git
cd AI-Security-Assistant

3. Sanal Ortam (Virtual Environment)

Bağımlılıkların çakışmaması için izole bir ortam oluşturun.
Bash:
# Windows için:
python -m venv venv
venv\Scripts\activate

# Mac/Linux için:
source venv/bin/activate

4. Kütüphanelerin Yüklenmesi:
Bashpip install -r requirements.txt

5. LLM Modelinin Hazırlanması
Arka planda kullanılacak Llama-3 (veya Mistral) modelini Ollama üzerinden çekin.
Bash
ollama pull llama3

"Projeyi çalıştırmak için 'models' klasörüne Llama-3 modelini (GGUF) indirip koymanız ve 'pip install -r requirements.txt' komutunu çalıştırmanız gerekmektedir."


⚙️ Veri Tabanı Kurulumu (Kritik Adım)
Uygulamayı başlatmadan önce, NVD (Ulusal Zafiyet Veritabanı) verilerinin indirilip vektör veritabanına işlenmesi gerekmektedir. Bu işlem internet hızına bağlı olarak 5-10 dakika sürebilir.
Bash
# Bu script, verileri çeker, temizler ve ChromaDB'ye gömer.
python scripts/setup_db.py

✅ Not: Konsolda "Database initialization complete" yazısını görene kadar bekleyin.

▶️ ÇalıştırmaSistemi tam kapasite kullanmak için Backend ve Frontend servislerini iki ayrı terminalde çalıştırmanız gerekmektedir.

Terminal 1: Backend (API) Başlatma
Bash
uvicorn backend.main:app --reload --port 8000

Backend şu adreste aktif olacaktır: http://localhost:8000/docs (Swagger UI)

Terminal 2: Frontend (Arayüz) BaşlatmaYeni bir terminal açın, sanal ortamı (venv) aktif edin ve şu komutu girin:

Bash
streamlit run frontend/app.py --server.port 8501

Tarayıcınız otomatik olarak açılacaktır. Açılmazsa http://localhost:8501 adresine gidin.

🧪 Kullanım Senaryoları:

Sistem iki farklı modda analiz yapabilir

:1. Hızlı Analiz (Fast Mode)Basit kural tabanlı kontroller yapar.

Girdi: "SQL Injection nedir?"
Çıktı: OWASP tanımı ve genel korunma yöntemleri.

2. Derin Analiz (AI + RAG Mode)
Model, vektör veritabanındaki gerçek CVE kayıtlarını tarayarak bağlam odaklı cevap verir.

Örnek Senaryo:

Kullanıcı Girdisi:"Müşteri verilerini tutan eski bir Java uygulamamız var ve Log4j kütüphanesi (v2.14) kullanılıyor. Bu durumun riskleri nelerdir?

"Sistemin Cevabı:
Risk Seviyesi: 🟥 KRİTİK (CVSS 10.0)
Tespit Edilen CVE: CVE-2021-44228 (Log4Shell)
Teknik Analiz: Saldırganlar JNDI lookup özelliği üzerinden uzaktan kod çalıştırabilir (RCE).
Öneri: Acil olarak Log4j sürümünü 2.17.1+ yükseltin veya log4j2.formatMsgNoLookups=true parametresini aktif edin.

🛠️ Teknoloji Yığını (Tech Stack)

Bileşen              Teknoloji              Açıklama

LLM Inference        Ollama                 Yerel model motoru (Latency: ~50ms)

Model                Llama-3 8B             Dil anlama ve üretim modeli

Backend Framework    FastAPI                Yüksek performanslı asenkron API

Frontend Framework   Streamlit              Python tabanlı hızlı veri arayüzü

Vector Database      ChromaDB               Semantik arama ve RAG hafızası

Data Source          NIST NVD               Resmi zafiyet veritabanı (JSON Feed)



import boto3

def upload_to_s3(file_name):
    # HATA: AWS Secret Key ve Access Key kodun içinde açık bir şekilde duruyor.
    # Bu kod GitHub'a atılırsa herkes bu anahtarları görüp sistemi ele geçirebilir.
    s3 = boto3.client(
        's3',
        aws_access_key_id='AKIAIOSFODNN7EXAMPLE',
        aws_secret_access_key='wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
    )
    
    s3.upload_file(file_name, 'my-bucket', file_name)

"Müşterilerin kredi kartı bilgilerini kendi veritabanımızda tutmadan ödeme almak ve PCI-DSS standartlarına uymak için nasıl bir ödeme altyapısı kurmalıyız?"

"Mobil uygulamamız ile sunucu arasındaki API haberleşmesinde verilerin araya girilip okunmasını (Man-in-the-Middle) engellemek için SSL Pinning işlemini nasıl uygularız?"

"Kullanıcı oturumlarının çalınmasını (Session Hijacking) önlemek adına cookie'lerde HttpOnly, Secure ve SameSite parametrelerini nasıl yapılandırmalıyız?"

"Veritabanımızdaki hassas kullanıcı verilerini (TCKN, adres vb.) şifreli saklamak (Encryption at Rest) için hangi algoritmaları ve anahtar yönetim stratejilerini önerirsin?"

"Yönetici (Admin) paneline yönelik Brute-Force saldırılarını engellemek için Rate Limiting ve IP kısıtlama kurallarını nasıl oluşturmalıyız?"

"Sitemizde kullanıcıların profil fotoğrafı yüklediği alanda zararlı dosya (shell) yüklenmesini engellemek için dosya tipi ve içerik kontrolünü kod tarafında nasıl yapmalıyız?"