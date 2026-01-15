@echo off
title FRONTEND SERVER (Streamlit)
color 0A

:: Scriptin olduğu klasöre git
cd /d "%~dp0"
cls

echo ================================================================
echo   PROJE BASLATILIYOR (Backend + Frontend)
echo ================================================================
echo.

:: 1. Sanal Ortam Kontrolü
if not exist "venv\Scripts\activate.bat" (
    color 0C
    echo [HATA] 'venv' klasoru bulunamadi!
    pause
    exit
)

:: 2. Sanal Ortamı Aktif Et
call venv\Scripts\activate

:: 3. BACKEND'i Yeni Pencerede Başlat
:: 'start' komutu yeni bir pencere açar, böylece iki sunucu aynı anda çalışır.
echo [1/2] Backend (Uvicorn) baslatiliyor...
start "BACKEND SERVER (Kapatmayin)" cmd /k "call venv\Scripts\activate && uvicorn backend.main:app --reload --port 8000"

:: Backend'in toparlanması için 3 saniye bekle
timeout /t 3 >nul

:: 4. FRONTEND'i Mevcut Pencerede Başlat
echo [2/2] Frontend (Streamlit) baslatiliyor...
echo Tarayici otomatik acilacak...
echo.

streamlit run frontend/app.py --server.port 8501

:: Eğer Streamlit kapanırsa buraya düşer
if %errorlevel% neq 0 (
    color 0C
    echo.
    echo [HATA] Frontend baslatilamadi. Dosya yollarini kontrol edin.
    pause
)