from llama_cpp import Llama

# Model dosyasının yolunu tam yazdığından emin ol
# Eğer dosya kod ile aynı klasördeyse sadece ismini yazman yeterli
model_name = "llama-3-8b.F16.gguf" 

print(f"{model_name} yükleniyor...")

try:
    # Modeli başlatıyoruz
    llm = Llama(
        model_path=model_name,
        n_ctx=2048,       # Modelin hafızası
        verbose=False     # Gereksiz kalabalık yazıları kapatır
    )
    print("Model başarıyla yüklendi! Test sorusu soruluyor...")

    # Test Sorusu
    system_prompt = "Sen siber güvenlik uzmanısın. Türkçe yanıt ver."
    user_input = "SQL Injection nedir?"

    output = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
        max_tokens=200
    )

    print("-" * 30)
    print("CEVAP:")
    print(output['choices'][0]['message']['content'])
    print("-" * 30)

except Exception as e:
    print(f"Bir hata oluştu: {e}")