# 1. Python 3.10 tabanlı hafif bir Linux sürümü kullan
FROM python:3.10-slim

# 2. Çalışma klasörünü ayarla
WORKDIR /app

# 3. LLaMA modelinin çalışması için gerekli C++ derleyicilerini kur
# (Bu adım olmadan llama-cpp-python kurulamaz!)
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# 4. Önce kütüphane listesini kopyala ve kur
# (Bu sayede kod değişse bile her seferinde baştan yükleme yapmaz)
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Şimdi bütün uygulama kodlarını içeri kopyala
COPY app/ .

# 6. Gradio'nun kullandığı portu dışarı aç
EXPOSE 7860

# 7. Uygulamayı başlat
CMD ["python", "app.py"]