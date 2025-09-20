# MyUserBot

Userbot template menggunakan **Pyrogram** dan **Telethon** dalam satu repo.

## 🚀 Cara Install

### 1. Clone Repo
```bash
git clone https://github.com/USERNAME/myuserbot.git
cd myuserbot
```

### 2. Install Dependensi
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi API
- Buat app di [my.telegram.org](https://my.telegram.org)
- Dapatkan `API_ID` dan `API_HASH`
- Masukkan ke dalam `main.py` (Telethon) atau gunakan `Client` config (Pyrogram).

### 4. Jalankan Bot
#### Pyrogram
```bash
python pyrogram_bot/main.py
```
#### Telethon
```bash
python telethon_bot/main.py
```

## ☁️ Deploy
- Bisa di deploy ke **Heroku**, **Railway**, atau VPS.  
- Pastikan `Procfile` sesuai dengan bot yang mau dijalankan.

## 📂 Struktur Folder
```
myuserbot/
│── pyrogram_bot/       # Bot versi Pyrogram
│   └── main.py
│── telethon_bot/       # Bot versi Telethon
│   └── main.py
│── requirements.txt    # Dependensi
│── Procfile            # Deploy config
│── .gitignore
│── README.md
```

---
Made with ❤️ for belajar Userbot
