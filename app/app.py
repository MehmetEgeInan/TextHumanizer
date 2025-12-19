import gradio as gr
from humanizer import get_response

def process_text(input_text):
    if not input_text:
        return "Lütfen bir metin giriniz."
    
    try:
        # humanizer.py içindeki fonksiyonu çağır
        return get_response(input_text)
    except Exception as e:
        return f"Bir hata oluştu: {str(e)}"

# Arayüz Tasarımı
with gr.Blocks(title="Akademik Metin İnsanlaştırıcı") as demo:
    gr.Markdown("# 🤖 Türkçe Akademik Metin İnsanlaştırıcı (LLaMA 3 Local)")
    gr.Markdown("Uzun akademik metinlerinizi yapay zeka ile daha akıcı ve doğal hale getirin. Verileriniz internete çıkmaz.")
    
    with gr.Row():
        input_box = gr.Textbox(
            label="Orijinal Akademik Metin", 
            lines=15, 
            placeholder="Metni buraya yapıştırın..."
        )
        output_box = gr.Textbox(
            label="İnsanlaştırılmış Çıktı", 
            lines=15,
            interactive=False
        )
    
    submit_btn = gr.Button("🚀 Metni İnsanlaştır", variant="primary")
    
    # Butona basılınca ne olacak?
    submit_btn.click(
        fn=process_text, 
        inputs=input_box, 
        outputs=output_box
    )

if __name__ == "__main__":
    # Docker içinde dışarıya açılması için 0.0.0.0 ve 7860 portunu kullanıyoruz
    demo.launch(server_name="0.0.0.0", server_port=7860)