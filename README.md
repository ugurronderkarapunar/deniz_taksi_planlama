# Personel Planlama

Streamlit arayüzü, Supabase (Postgres) veri katmanı.

## Yerel çalıştırma
```
pip install -r requirements.txt
streamlit run app.py
```

## Sırlar
Supabase bilgileri `.streamlit/secrets.toml` dosyasında tutulur ve git'e eklenmez.
Örnek:
```
[supabase]
url = "https://xxxx.supabase.co"
key = "publishable-key-buraya"
```
