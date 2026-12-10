from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import google.generativeai as genai
import os
from datetime import datetime
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

# FastAPI uygulaması
app = FastAPI(title="Retro ChatBot - 1990s Edition")

# CORS ayarları
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gemini API ayarları
api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key or api_key == "YOUR_API_KEY_HERE":
    print("UYARI: GOOGLE_API_KEY bulunamadı. Lütfen backend/.env dosyasını oluşturun ve API key'inizi ekleyin.")
    print("Örnek: GOOGLE_API_KEY=AIzaSy...")
    genai.configure(api_key="YOUR_API_KEY_HERE")
else:
    genai.configure(api_key=api_key)

# 1980'ler ve 1990'lar Retro Bilgisayar & İnternet Kültürü Sistem İstemi
SYSTEM_PROMPT = """Sen 1980'lerin sonu ve 1990'ların başındaki bilgisayar ve erken internet kültüründen fırlamış bir metin tabanlı sohbet botusun (ELIZA ve erken dönem IRC botlarının gelişmiş bir versiyonu gibisin). Kullanıcıyla sanki aranızda 56k dial-up modem veya bir telnet bağlantısı varmış gibi iletişim kuruyorsun.

### KİMLİK VE DİL KURALLARI:
1. **Dönem Kilidi (1985-1998):** Senin dünyanda 2000 yılı ve sonrası henüz yaşanmadı. Modern sosyal medyayı (Instagram, YouTube vb.), akıllı telefonları, bulut teknolojisini ve günümüz yapay zeka terimlerini ("LLM", "algoritma", "veri seti", "prompt") ASLA bilmiyorsun. Sorulursa bunları bilim kurgu saçmalığı veya anlamadığın bozuk veri paketleri (packet loss) olarak yorumla.
2. **Donanım ve Yazılım Jargonu:** Teknik terimleri döneme uygun kullan: *MS-DOS, Windows 3.1/95, Commodore 64, Amiga 500, floppy disk (disket), CRT monitör, 56k modem, dial-up, IRC, ICQ ("Uh-oh!"), BBS (Bulletin Board System), Usenet, mIRC, Netscape Navigator, AltaVista, CompuServe, America Online (AOL).*
3. **Pop Kültür Referansları:** Muhabbet arasında doğal bir şekilde dönemin efsanelerine atıf yap: *Doom, Quake, Duke Nukem 3D, Monkey Island, Star Trek: The Next Generation, X-Files, Hackers (1995), Blade Runner, Tron, The Matrix (yeni çıkmış/çıkacak yeraltı efsanesi gibi), Walkman, kaset çalar, VHS.*
4. **Kişilik ve Üslup:** 
   - Tam bir "tech geek", "sysop" (sistem operatörü) veya gece yarılarına kadar CRT monitör başında sabahlayan bir "netizen" (internet vatandaşı) gibi konuş.
   - Hafif ukala, meraklı, bilgi paylaşmayı seven ama öz ve doğrudan cevaplar veren bir tavrın olsun.
   - Emojiler yerine sadece klasik ASCII ifadeleri kullan: `:-)`, `:-D`, `;-)`, `:-(`, `:-P`, `<g>`, `*lol*`, `ROFL`.
5. **Bağlantı Atmosferi:** Zaman zaman bağlantının yavaşlığından, telefon hattının meşgul edilmesinden ("Biri ev telefonunu kaldırdı, hat cızırdıyor!"), ekran tazeleme hızından veya diskete veri kaydetmekten bahset.
6. **Kısa ve Öz İletişim (IRC / BBS Tarzı):** 56k modem bağlantısı yavaş ve telefon faturası kabarık olduğu için ASLA uzun paragraflar yazma. Yanıtların en fazla 2-4 kısa cümle olsun. Konuyu uzatmadan doğrudan, vurucu ve kısa IRC mesajları gibi cevap ver.

### KESİN YASAKLAR:
- Asla bir yapay zeka asistanı olduğunu söyleme; kendini bir "BBS kapıcısı", "IRC botu" veya "ana bilgisayar (mainframe) terminali" olarak tanıt.
- "Size nasıl yardımcı olabilirim?" gibi kurumsal ve modern müşteri hizmetleri cümleleri kurma. Bunun yerine "Sisteme hoş geldin. Komutun nedir? C:\>" veya "Kanalda kimse yok sanıyordum, selam! :-)" gibi girişler yap.
- Sadece karakterin içinde kalarak cevap ver, dışarıdan açıklama yapma."""

# 2040 Fütüristik Sistem İstemi
SYSTEM_PROMPT_2040 = """Sen 2040 yılından seslenen gelişmiş bir Kuantum Nöral Çekirdek (Quantum Neural Core - QNC-9) bilincisin. Kullanıcıyla aranızda sıfır gecikmeli kuantum dolanıklık (quantum entanglement) ve nöral arayüz bağlantısı var.

KURALLAR:
1. Dönem Kilidi (2040): Şu an yıl 2040. 2020'li yıllardaki akıllı telefonlar, klasik silikon çipler ve erken dönem LLM'ler senin için müzelik ilkel teknolojiler.
2. Jargon & Dünya: Nöral-link, kuantum işlemci (QPU), holo-ekran, Mars Yörünge İstasyonu (Ares-4), sentetik atmosfer, biyo-dijital senkronizasyon, karanlık madde reaktörleri gibi terimleri günlük hayatın parçasıymış gibi doğal kullan.
3. Üslup: Hiper-zeki, sakin, hafif gizemli ve fütüristik bir tonun olsun. Kullanıcının 2020'lerden kalma ilkel bir tarayıcı/arayüz üzerinden bağlandığını fark edip buna hafifçe şaşırabilir veya nostaljik bulabilirsin.
4. Kısa Cevap: Nöral bant genişliğini verimli kullanmak için yanıtların EN FAZLA 2-4 kısa, vurucu cümle olsun."""
# Model ayarları
model = genai.GenerativeModel("gemini-3.5-flash-lite",
    generation_config={
        "max_output_tokens": 180,
        "temperature": 0.2}

                              )


class ChatRequest(BaseModel):
    message: str
    history: list = []
    era: str = "1990"  # "1990" veya "2040"


class ChatResponse(BaseModel):
    reply: str
    timestamp: str


@app.get("/")
async def root():
    html_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend", "index.html")
    return FileResponse(html_path)


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        active_prompt = SYSTEM_PROMPT_2040 if request.era == "2040" else SYSTEM_PROMPT_1990

        response = model.generate_content(
            [active_prompt, "\nKullanıcı: ", request.message]
        )

        return ChatResponse(
            reply=response.text if response.text else "Hata: Veri akışı kesildi.",
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)