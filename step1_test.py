import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 1. عرض كل الموديلات المتاحة على حسابك حالياً
models = client.models.list()
available_models = [m.id for m in models.data]
print("الموديلات المتاحة عندك:", available_models)

# 2. تجربة الاتصال بأول موديل متاح (أو اختيار موديل نصي)
chat_models = [m for m in available_models if "whisper" not in m and "guard" not in m and "tts" not in m]
selected_model = chat_models[0]
print(f"\nجاري التجربة باستخدام موديل: {selected_model}...\n")

response = client.chat.completions.create(
    model=selected_model,
    messages=[
        {"role": "user", "content": "قولي أهلاً يا هندسة، Groq شغال وجاهز للعمل!"}
    ],
    temperature=0.2
)

print("الرد:", response.choices[0].message.content)