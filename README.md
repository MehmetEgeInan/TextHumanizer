# TextHumanizer
Offline Turkish Academic Text Humanizer powered by Local LLMs & Docker.

🛠️ Kurulum
Bu projeyi çalıştırmak için bilgisayarınızda Docker Desktop yüklü olmalıdır.

1. Repoyu Klonlayın
Bash

git clone https://github.com/KULLANICI_ADINIZ/TezHumanizer.git
cd TezHumanizer
2. Yapay Zeka Modelini İndirin (Çok Önemli!)
Bu repo, boyutları çok büyük olduğu için yapay zeka modelini içermez. Aşağıdaki modellerden birini indirip projedeki models/ klasörünün içine atmalısınız.

Seçenek A (Önerilen - Yüksek Kalite): Meta-Llama-3-8B-Instruct.Q4_K_M.gguf (~5 GB)

Seçenek B (Hız Odaklı - Düşük Sistem): Phi-3-mini-4k-instruct.Q4_K_M.gguf (~2.5 GB)

İndirdiğiniz dosyayı models/ klasörüne taşıyın. Klasör yapınız şöyle görünmelidir:

Plaintext

TezHumanizer/
├── app/
├── models/
│   └── Meta-Llama-3-8B-Instruct.Q4_K_M.gguf
├── docker-compose.yml
├── Dockerfile
└── README.md
3. Sistemi Başlatın
Terminali proje klasöründe açın ve şu komutu girin:

Bash

docker-compose up --build

İlk kurulumda gerekli kütüphanelerin indirilmesi internet hızınıza bağlı olarak birkaç dakika sürebilir.

4. Kullanım
Kurulum bittiğinde terminalde Running on local URL: http://0.0.0.0:7860 yazısını göreceksiniz. Tarayıcınızdan şu adrese gidin:

👉 http://localhost:7860
