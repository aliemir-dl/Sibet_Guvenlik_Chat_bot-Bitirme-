import os
import sys

print("-" * 50)
print("🕵️ SİSTEM TEŞHİS ARACI ÇALIŞIYOR...")
print("-" * 50)

# 1. Klasör Konumu Kontrolü
mevcut_konum = os.getcwd()
print(f"📂 Şu anki Çalışma Dizini: {mevcut_konum}")

# 2. Klasörler Var mı?
backend_yolu = os.path.join(mevcut_konum, "backend")
frontend_yolu = os.path.join(mevcut_konum, "frontend")
models_yolu = os.path.join(mevcut_konum, "models")

print(f"📁 Backend Klasörü: {'✅ VAR' if os.path.exists(backend_yolu) else '❌ YOK'}")
print(f"📁 Frontend Klasörü: {'✅ VAR' if os.path.exists(frontend_yolu) else '❌ YOK'}")
print(f"📁 Models Klasörü: {'✅ VAR' if os.path.exists(models_yolu) else '❌ YOK'}")

# 3. Model Dosyası Kontrolü
model_dosyalari = []
if os.path.exists(models_yolu):
    model_dosyalari = [f for f in os.listdir(models_yolu) if f.endswith(".gguf")]
    
if model_dosyalari:
    print(f"🧠 Model Dosyası: ✅ BULUNDU ({model_dosyalari[0]})")
else:
    print("🧠 Model Dosyası: ❌ BULUNAMADI! (Models klasörü boş mu?)")

print("-" * 30)

# 4. İçe Aktarma (Import) Testleri
sys.path.append(mevcut_konum) # Ana dizini yola ekle

print("🔌 Modül Testleri Başlıyor:")

# A) Fast Analyzer Testi
try:
    from backend import fast_analyzer
    print("  ✅ Hızlı Modül (backend.fast_analyzer): BAŞARILI")
    # Pydantic testi
    try:
        import pydantic
        print("     ✅ Kütüphane (pydantic): YÜKLÜ")
    except ImportError:
        print("     ❌ Kütüphane (pydantic): EKSİK!")
except ImportError as e:
    print(f"  ❌ Hızlı Modül HATASI: {e}")

# B) Local Engine Testi
try:
    from backend import local_engine
    print("  ✅ Yapay Zeka Motoru (backend.local_engine): BAŞARILI")
    # Llama-cpp testi
    try:
        import llama_cpp
        print("     ✅ Kütüphane (llama_cpp): YÜKLÜ")
    except ImportError:
        print("     ❌ Kütüphane (llama_cpp): EKSİK!")
except ImportError as e:
    print(f"  ❌ Yapay Zeka Motoru HATASI: {e}")

print("-" * 50)
print("🏁 TEŞHİS BİTTİ. Lütfen bu çıktıyı kopyalayıp bana at.")
print("-" * 50)