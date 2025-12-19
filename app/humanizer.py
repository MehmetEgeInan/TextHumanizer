import os
import multiprocessing
from llama_cpp import Llama

# EĞER PHI-3 İNDİRDİYSEN ONUN ADINI YAZ. YOKSA LLAMA KALABİLİR (AMA YAVAŞ OLUR).
# Önerilen: "models/Phi-3-mini-4k-instruct.Q4_K_M.gguf"
MODEL_PATH = "models/Meta-Llama-3-8B-Instruct.Q4_K_M.gguf" 

print(f"Model yükleniyor... ({MODEL_PATH}) - HIZLI MOD")

# İşlemci çekirdek sayısını bul (Hız için kritik)
cpu_count = multiprocessing.cpu_count()
optimal_threads = max(1, cpu_count - 1) # Sistemi kilitlememek için 1 eksiği

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,        # 8192 çok yavaşlatır. 4096 çoğu makale için yeterlidir.
    n_threads=optimal_threads, # Tüm çekirdekleri kullan
    n_batch=512,       # Prompt okuma hızını artırır
    n_gpu_layers=0, 
    verbose=False      # Logları kapatıp az da olsa hız kazan
)

# SADECE 3 KRİTİK ÖRNEK (CPU DOSTU FEW-SHOT)
FEW_SHOT_LITE = """
ÖRNEK 1 (GİRİŞ):
Girdi: "Bu çalışmada veriler analiz edilmiştir."
Çıktı: "Bu çalışmamızda verileri analiz ettik."

ÖRNEK 2 (YÖNTEM):
Girdi: "Yöntem olarak Derin Öğrenme kullanılmıştır. Başarı oranı %95'tir."
Çıktı: "Yöntem olarak Derin Öğrenme kullandık ve %95 başarı oranına ulaştık."

ÖRNEK 3 (SONUÇ):
Girdi: "Sonuçlar literatürle uyumludur. Ancak maliyet yüksektir."
Çıktı: "Sonuçlarımız literatürle uyumlu olsa da, maliyetin yüksek olduğunu not etmeliyiz."
"""

def get_response(user_text):
    system_prompt = f"""Sen uzman bir akademik yazarsın.
    Görevin: Metni "BİZ" (1. Çoğul Şahıs) diliyle, ETKEN ve AKICI Türkçeye çevirmek.
    
    TARZIN BU OLMALI:
    {FEW_SHOT_LITE}
    
    KURALLAR:
    1. Pasifleri Aktif yap ("Yapıldı" -> "Yaptık").
    2. Teknik terimleri ve [1] gibi referansları KORU.
    3. Sadece Türkçe yaz.
    """

    prompt = f"""<|user|>
Aşağıdaki metni "Biz" diliyle ve akıcı bir şekilde yeniden yaz:
{user_text}
<|end|>
<|assistant|>
İNSANLAŞTIRILMIŞ METİN:
"""
    # NOT: Phi-3 kullanırsan prompt formatı <|user|> ... <|assistant|> şeklindedir.
    # LLaMA 3 kullanıyorsan eski format kalabilir ama bu format da genelde çalışır.

    output = llm(
        prompt,
        max_tokens=2048,    # Çıktı limitini biraz kıstık (hız için)
        temperature=0.6, 
        top_p=0.9,
        repeat_penalty=1.1, 
        stop=["<|end|>", "<|eot_id|>"], # Her iki modelin de durma komutu
        echo=False
    )
    
    return "İNSANLAŞTIRILMIŞ METİN:\n" + output['choices'][0]['text']