# ⏳ Time-Shift ChatBot — Windows 3.1 (1993) & Quantum OS (2040) Edition

1980'lerin sonu ve 1990'ların başındaki erken internet, BBS (Bulletin Board System) ve IRC kültürünü **Microsoft Windows 3.1** pencere estetiğiyle sunan; tek bir butonla **2040 yılının Kuantum Nöral Arayüzüne (QNC-9)** dönüşebilen yapay zeka destekli çift dönemli sohbet uygulaması.

> **1993 Terminal:** `ATDT 0212-555-1994` -> `CONNECT 56000/ARQ/V90/LAPM/V42BIS`  
> **2040 Quantum OS:** `[ZAMAN KAYMASI TAMAMLANDI -> YIL 2040] QNC-9 Nöral Çekirdek Çevrimiçi.`

---

## ✨ Özellikler

- **Tek Tıkla Zaman Yolculuğu (1993 ↔ 2040):** Üst menüdeki **"🚀 MODERNLEŞTİR"** butonu ile arayüzün görsel tasarımı, ses efektleri ve yapay zekanın bilinci anında 1993 yılından 2040 yılına geçiş yapar.
- **Dönem Kilitli Çift Yapay Zeka Kişiliği:**
  - **1993 Modu (BBS SysOp / IRC Botu):** 2000 yılı ve sonrasını bilmez. Modern terimleri ("algoritma", "bulut", "akıllı telefon") bozuk veri paketi (*packet loss*) veya bilim kurgu olarak yorumlar; sadece klasik ASCII ifadeler (`:-)`, `*lol*`) kullanır.
  - **2040 Modu (QNC-9 Kuantum Çekirdeği):** Nöral-link, kuantum dolanıklık bağlantısı, Mars Yörünge İstasyonu (Ares-4) ve biyo-dijital senkronizasyon gibi 2040 dünyasına ait kavramlarla konuşan hiper-zeki ve fütüristik bir bilinçtir.
- **Dinamik Çift Arayüz Tasarımı:**
  - **Windows 3.1 Estetiği:** Başlat menüsü olmayan Program Yöneticisi tasarımı, 3D gri kenarlıklar (`#C0C0C0`), klasik lacivert başlık çubuğu (`#000080`), masaüstü simgeleri ve CRT yeşil fosforlu terminal ekranı.
  - ![img.png](img.png)
  - **2040 Glassmorphism & Neon UI:** Derin uzay arka planı, yarı saydam buzlu cam paneller, neon camgöbeği/mor parlamalar ve Holo-Dock alt menüsü.
  - ![img_1.png](img_1.png)
- **Canlı Donanım & Ses Simülasyonu:**
  - Veri gönderimi (`SD` / `TX-Q`) ve alımı (`RD` / `RX-Q`) sırasında gerçek zamanlı yanıp sönen sanal durum LED'leri.
  - Harici ses dosyası gerektirmeden **Web Audio API** ile sentezlenen, aktif zaman dilimine göre değişen ses efektleri (1993 PC Speaker kare dalga bip sesleri ve 2040 fütüristik synth frekansları).
- **Sıfır Build Adımı:** Frontend tamamen saf HTML5, CSS3 ve Vanilla JavaScript ile geliştirilmiştir; doğrudan FastAPI üzerinden sunulur.

---

## 🛠️ Kullanılan Teknolojiler

- **Backend:** Python 3.10+, FastAPI, Uvicorn, Pydantic
- **AI Entegrasyonu:** Google Generative AI SDK (`google-generativeai`)
- **Frontend:** Vanilla HTML5, CSS3 (CSS Variables, Glassmorphism & Windows 3.1 UI), JavaScript (ES6+), Web Audio API

---

## 📂 Proje Yapısı

```text
time-shift-retro-chatbot/
├── backend/
│   ├── main.py             # FastAPI sunucusu, dönem yönlendirmesi (1990/2040) ve Gemini API
│   ├── requirements.txt    # Python bağımlılıkları
│   └── .env                # Ortam değişkenleri (API anahtarı - Git'e dahil edilmez)
├── frontend/
│   └── index.html          # Dinamik Windows 3.1 & 2040 Quantum OS arayüzü
├── .gitignore
└── README.md