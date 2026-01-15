

# import streamlit as st
# import requests
# import sys
# import os
# import subprocess # Statik analiz komutlarını çalıştırmak için
# from typing import Optional, Dict, List, Any

# # --- SİSTEM YOLLARI ---
# try:
#     current_dir = os.path.dirname(os.path.abspath(__file__))
#     project_root = os.path.dirname(current_dir)
#     if project_root not in sys.path:
#         sys.path.append(project_root)
# except Exception:
#     pass

# API_BASE_URL = "http://localhost:8000/api/v1"

# # --- LOCAL LLM YÜKLEME ---
# AI_ENGINE_READY = False
# try:
#     from backend.local_engine import LocalLLM
#     AI_ENGINE_READY = True
# except ImportError:
#     pass

# @st.cache_resource
# def load_local_ai():
#     if AI_ENGINE_READY:
#         return LocalLLM()
#     return None

# # --- DÜZELTİLMİŞ STATİK ANALİZ FONKSİYONU (UTF-8 ZORLAMA MODU) ---
# def run_static_analysis(code_snippet):
#     """
#     Bandit aracını Windows kodlama hatalarını aşarak çalıştırır.
#     """
#     temp_filename = "temp_scan_code.py"
    
#     # 1. Kodu UTF-8 olarak dosyaya yaz
#     with open(temp_filename, "w", encoding="utf-8") as f:
#         f.write(code_snippet)
        
#     try:
#         # 2. Ortam Değişkenlerini Ayarla (Windows için Kritik Adım!)
#         # Bu işlem, Bandit'e "Çıktıyı verirken UTF-8 kullan, Windows ayarına bakma" der.
#         my_env = os.environ.copy()
#         my_env["PYTHONIOENCODING"] = "utf-8"

#         # 3. Bandit aracını çalıştır
#         result = subprocess.run(
#             ["bandit", "-r", temp_filename], 
#             capture_output=True, 
#             text=False,       # Ham veri (byte) olarak alıyoruz
#             env=my_env        # <--- İŞTE SİHİRLİ DOKUNUŞ BURASI
#         )
        
#         # 4. Gelen veriyi güvenli bir şekilde metne çevir
#         # errors='replace' sayesinde bozuk karakter olsa bile çökmez, yerine ? koyar.
#         stdout_text = result.stdout.decode("utf-8", errors="replace")
#         stderr_text = result.stderr.decode("utf-8", errors="replace")
        
#         output = stdout_text + "\n" + stderr_text

#     except Exception as e:
#         output = f"Statik analiz hatası: {e}"
        
#     # 5. Geçici dosyayı temizle
#     if os.path.exists(temp_filename):
#         os.remove(temp_filename)
        
#     return output


# # --- API YARDIMCI SINIFLARI ---
# class FrontendAnalysisResponse:
#     def __init__(self, data):
#         self.status = data.get("status", "error")
#         self.summary = data.get("summary", "")
#         self.risk_level = data.get("risk_level", "Bilinmiyor")
#         self.cve_id_matches = data.get("cve_id_matches", [])
#         self.framework_matches = data.get("framework_matches", {})
#         self.suggestions = data.get("security_suggestions", {})
#         self.mode_used = data.get("mode_used", "")
#         self.processing_time_ms = data.get("processing_time_ms", 0)

# def call_analysis_api(req, mode):
#     try:
#         resp = requests.post(f"{API_BASE_URL}/analyze", json={"requirement_text": req, "analysis_mode": mode, "standard_frameworks": ["OWASP"]}, timeout=60)
#         return FrontendAnalysisResponse(resp.json())
#     except: return None

# def get_risk_color(level: str) -> str:
#     level = level.upper()
#     if level == "KRİTİK": return "red"
#     if level == "YÜKSEK": return "orange"
#     if level == "ORTA": return "yellow"
#     if level == "DÜŞÜK": return "green"
#     return "gray"

# def display_results(res):
#     st.markdown("---")
#     risk_color = get_risk_color(res.risk_level)
#     st.markdown(f"<div style='background-color: {risk_color}; padding: 10px; border-radius: 5px; color: white; text-align: center;'><h3>RISK: {res.risk_level}</h3></div>", unsafe_allow_html=True)
    
#     c1, c2 = st.columns([1, 2])
#     with c1:
#         st.info(res.summary)
#         if res.cve_id_matches: st.code(", ".join(res.cve_id_matches))
#     with c2:
#         if res.suggestions.get('short_term'):
#             for s in res.suggestions['short_term']: st.success(f"✔️ {s}")

# # --- ANA ARAYÜZ ---
# def main_dashboard():
#     st.set_page_config(layout="wide", page_title="AI Security Assistant")
#     st.title("🛡️ CyberGuard: Hibrit Güvenlik Paneli")

#     # --- YAN PANEL ---
#     with st.sidebar:
#         st.header("⚙️ Kontrol Paneli")
#         analysis_mode = st.radio("Gereksinim Analiz Modu:", ("auto", "fast", "ai"), index=2)
#         st.markdown("---")
#         if AI_ENGINE_READY:
#             st.success("🟢 Yerel Yapay Zeka: AKTİF")
#         else:
#             st.error("🔴 Yerel Yapay Zeka: PASİF")
            
#         if st.button("🔄 Motoru Yeniden Başlat"):
#             st.cache_resource.clear()
#             st.rerun()

#     tab1, tab2, tab3 = st.tabs(["📋 Gereksinim Analizi", "🕵️ Kod Güvenlik Analizi", "💬 Sohbet Asistanı"])

#     # TAB 1: GEREKSİNİM
#     with tab1:
#         st.subheader("📋 Gereksinim ve Standart Uyumluluğu")
#         req = st.text_area("Gereksinim:", height=150)
#         if st.button("Analiz Et", type="primary"):
#             if req:
#                 with st.spinner("API ile analiz ediliyor..."):
#                     res = call_analysis_api(req, analysis_mode)
#                     if res: display_results(res)
#             else: st.warning("Metin girin.")

#     # TAB 2: KOD ANALİZİ (GÜNCELLENEN KISIM)
#     with tab2:
#         st.subheader("🕵️ Kod Güvenlik Taraması (Statik + Yapay Zeka)")
#         st.info("Kodu yapıştırın. Sistem hem Statik Analiz (Bandit) hem de Yapay Zeka ile tarayacaktır.")
        
#         code = st.text_area("Python Kod Bloğu:", height=300)
        
#         if st.button("🛡️ Tam Taramayı Başlat"):
#             if code:
#                 # 1. Statik Analiz (Bandit)
#                 with st.expander("📊 Adım 1: Statik Kod Analizi Raporu (Bandit)", expanded=True):
#                     with st.spinner("Statik kurallar taranıyor..."):
#                         static_result = run_static_analysis(code)
#                         if "No issues identified" in static_result:
#                             st.success("✅ Statik analizde belirgin bir güvenlik açığı bulunamadı.")
#                         else:
#                             st.warning("⚠️ Statik Analiz Bulguları:")
#                             st.code(static_result, language="bash")

#                 # 2. Yapay Zeka Analizi (Llama-3)
#                 if AI_ENGINE_READY:
#                     with st.expander("🧠 Adım 2: Yapay Zeka Derin Analizi (Llama-3)", expanded=True):
#                         engine = load_local_ai()
#                         if engine:
#                             with st.spinner("Yapay zeka mantıksal analiz yapıyor..."):
#                                 st.markdown(engine.generate(code, mode="code_analysis"))
#                 else:
#                     st.error("Yapay Zeka motoru bulunamadı.")
#             else:
#                 st.warning("Lütfen kod girin.")

#     # TAB 3: SOHBET
#     with tab3:
#         st.subheader("💬 Uzman Sohbeti")
#         if "messages" not in st.session_state: st.session_state.messages = []
#         for msg in st.session_state.messages: st.chat_message(msg["role"]).markdown(msg["content"])
        
#         if prompt := st.chat_input("Sor..."):
#             st.session_state.messages.append({"role": "user", "content": prompt})
#             st.chat_message("user").markdown(prompt)
#             if AI_ENGINE_READY:
#                 engine = load_local_ai()
#                 if engine:
#                     with st.chat_message("assistant"):
#                         ans = engine.generate(prompt, mode="chat")
#                         st.markdown(ans)
#                     st.session_state.messages.append({"role": "assistant", "content": ans})

# if __name__ == "__main__":
#     main_dashboard()



import streamlit as st
import requests
import sys
import os
import subprocess # Statik analiz komutlarını çalıştırmak için
from typing import Optional, Dict, List, Any

# --- SİSTEM YOLLARI ---
try:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    if project_root not in sys.path:
        sys.path.append(project_root)
except Exception:
    pass

# API Adresi
API_BASE_URL = "http://localhost:8000/api/v1"

# --- LOCAL LLM YÜKLEME ---
AI_ENGINE_READY = False
try:
    # Backend klasöründen motoru çekmeye çalışıyoruz
    from backend.local_engine import LocalLLM
    AI_ENGINE_READY = True
except ImportError:
    pass

@st.cache_resource
def load_local_ai():
    if AI_ENGINE_READY:
        return LocalLLM()
    return None

# --- DÜZELTİLMİŞ STATİK ANALİZ FONKSİYONU (GARANTİLİ YÖNTEM) ---
def run_static_analysis(code_snippet):
    """
    Bandit aracını 'python -m bandit' şeklinde çalıştırarak
    Windows 'Dosya Bulunamadı' hatasını çözer.
    """
    temp_filename = "temp_scan_code.py"
    
    # 1. Kodu UTF-8 olarak dosyaya yaz
    with open(temp_filename, "w", encoding="utf-8") as f:
        f.write(code_snippet)
        
    output = ""
    try:
        # 2. Ortam Değişkenlerini Ayarla
        my_env = os.environ.copy()
        my_env["PYTHONIOENCODING"] = "utf-8"

        # 3. Bandit aracını GÜVENLİ MODDA çalıştır
        # sys.executable: Şu an çalışan python.exe'nin tam yolunu verir.
        # -m bandit: Bandit'i modül olarak çağırır (WinError 2 hatasını kesin çözer).
        command = [sys.executable, "-m", "bandit", "-r", temp_filename, "-f", "txt"]
        
        result = subprocess.run(
            command, 
            capture_output=True, 
            text=False,       # Ham byte olarak alıyoruz (decode kontrolü bizde)
            env=my_env        
        )
        
        # 4. Çıktıyı Decode Et
        stdout_text = result.stdout.decode("utf-8", errors="replace")
        stderr_text = result.stderr.decode("utf-8", errors="replace")
        
        output = stdout_text + "\n" + stderr_text

    except FileNotFoundError:
        output = "HATA: Python veya Bandit bulunamadı. Lütfen 'pip install bandit' yaptığınızdan emin olun."
    except Exception as e:
        output = f"Statik analiz hatası: {str(e)}"
        
    # 5. Geçici dosyayı temizle
    if os.path.exists(temp_filename):
        try:
            os.remove(temp_filename)
        except:
            pass # Dosya silinemezse programı durdurma
        
    return output


# --- API YARDIMCI SINIFLARI ---
class FrontendAnalysisResponse:
    def __init__(self, data):
        self.status = data.get("status", "error")
        self.summary = data.get("summary", "")
        self.risk_level = data.get("risk_level", "Bilinmiyor")
        self.cve_id_matches = data.get("cve_id_matches", [])
        self.framework_matches = data.get("framework_matches", {})
        self.suggestions = data.get("security_suggestions", {})
        self.mode_used = data.get("mode_used", "")
        self.processing_time_ms = data.get("processing_time_ms", 0)

def call_analysis_api(req, mode):
    try:
        resp = requests.post(f"{API_BASE_URL}/analyze", json={"requirement_text": req, "analysis_mode": mode, "standard_frameworks": ["OWASP"]}, timeout=60)
        return FrontendAnalysisResponse(resp.json())
    except: return None

def get_risk_color(level: str) -> str:
    level = level.upper()
    if level == "KRİTİK": return "red"
    if level == "YÜKSEK": return "orange"
    if level == "ORTA": return "yellow"
    if level == "DÜŞÜK": return "green"
    return "gray"

def display_results(res):
    st.markdown("---")
    risk_color = get_risk_color(res.risk_level)
    st.markdown(f"<div style='background-color: {risk_color}; padding: 10px; border-radius: 5px; color: white; text-align: center;'><h3>RISK: {res.risk_level}</h3></div>", unsafe_allow_html=True)
    
    c1, c2 = st.columns([1, 2])
    with c1:
        st.info(res.summary)
        if res.cve_id_matches: st.code(", ".join(res.cve_id_matches))
    with c2:
        if res.suggestions.get('short_term'):
            for s in res.suggestions['short_term']: st.success(f"✔️ {s}")

# --- ANA ARAYÜZ ---
def main_dashboard():
    st.set_page_config(layout="wide", page_title="AI Security Assistant")
    st.title("🛡️ CyberGuard: Hibrit Güvenlik Paneli")

    # --- YAN PANEL ---
    with st.sidebar:
        st.header("⚙️ Kontrol Paneli")
        analysis_mode = st.radio("Gereksinim Analiz Modu:", ("auto", "fast", "ai"), index=2)
        st.markdown("---")
        if AI_ENGINE_READY:
            st.success("🟢 Yerel Yapay Zeka: AKTİF")
        else:
            st.error("🔴 Yerel Yapay Zeka: PASİF")
            
        if st.button("🔄 Motoru Yeniden Başlat"):
            st.cache_resource.clear()
            st.rerun()

    tab1, tab2, tab3 = st.tabs(["📋 Gereksinim Analizi", "🕵️ Kod Güvenlik Analizi", "💬 Sohbet Asistanı"])

    # TAB 1: GEREKSİNİM
    with tab1:
        st.subheader("📋 Gereksinim ve Standart Uyumluluğu")
        req = st.text_area("Gereksinim:", height=150)
        if st.button("Analiz Et", type="primary"):
            if req:
                with st.spinner("API ile analiz ediliyor..."):
                    res = call_analysis_api(req, analysis_mode)
                    if res: display_results(res)
            else: st.warning("Metin girin.")

    # TAB 2: KOD ANALİZİ (GÜNCELLENEN KISIM)
    with tab2:
        st.subheader("🕵️ Kod Güvenlik Taraması (Statik + Yapay Zeka)")
        st.info("Kodu yapıştırın. Sistem hem Statik Analiz (Bandit) hem de Yapay Zeka ile tarayacaktır.")
        
        code = st.text_area("Python Kod Bloğu:", height=300)
        
        if st.button("🛡️ Tam Taramayı Başlat"):
            if code:
                # 1. Statik Analiz (Bandit)
                with st.expander("📊 Adım 1: Statik Kod Analizi Raporu (Bandit)", expanded=True):
                    with st.spinner("Statik kurallar taranıyor..."):
                        static_result = run_static_analysis(code)
                        
                        # Bandit bazen boş çıktı dönebilir, kontrol edelim
                        if not static_result.strip():
                             st.info("ℹ️ Bandit taraması tamamlandı, bulgu yok veya çıktı boş.")
                        elif "No issues identified" in static_result:
                            st.success("✅ Statik analizde belirgin bir güvenlik açığı bulunamadı.")
                        else:
                            st.warning("⚠️ Statik Analiz Bulguları:")
                            st.code(static_result, language="bash")

                # 2. Yapay Zeka Analizi (Llama-3)
                if AI_ENGINE_READY:
                    with st.expander("🧠 Adım 2: Yapay Zeka Derin Analizi (Llama-3)", expanded=True):
                        engine = load_local_ai()
                        if engine:
                            with st.spinner("Yapay zeka mantıksal analiz yapıyor..."):
                                st.markdown(engine.generate(code, mode="code_analysis"))
                else:
                    st.error("Yapay Zeka motoru bulunamadı.")
            else:
                st.warning("Lütfen kod girin.")

    # TAB 3: SOHBET
    with tab3:
        st.subheader("💬 Uzman Sohbeti")
        if "messages" not in st.session_state: st.session_state.messages = []
        for msg in st.session_state.messages: st.chat_message(msg["role"]).markdown(msg["content"])
        
        if prompt := st.chat_input("Sor..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.chat_message("user").markdown(prompt)
            if AI_ENGINE_READY:
                engine = load_local_ai()
                if engine:
                    with st.chat_message("assistant"):
                        ans = engine.generate(prompt, mode="chat")
                        st.markdown(ans)
                    st.session_state.messages.append({"role": "assistant", "content": ans})

if __name__ == "__main__":
    main_dashboard()