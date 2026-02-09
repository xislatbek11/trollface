# Phonk Music Videos - Django Sayt

Phonk musiqalar videosini ko'rsatadigan va yuklab olish imkoniyati bo'lgan Django sayti.

## O'rnatish

1. Virtual environment yaratish:
```bash
python -m venv venv
```

2. Virtual environment ni faollashtirish:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. Kerakli paketlarni o'rnatish:
```bash
pip install -r requirements.txt
```

4. Ma'lumotlar bazasini yaratish:
```bash
python manage.py makemigrations
python manage.py migrate
```

**Muhim:** Agar allaqachon ma'lumotlar bazasi bo'lsa va video fayl maydoni qo'shildi, migration qilish kerak:
```bash
python manage.py makemigrations videos
python manage.py migrate
```

5. Superuser yaratish (admin panel uchun):
```bash
python manage.py createsuperuser
```

6. Server ni ishga tushirish:
```bash
python manage.py runserver
```

7. Brauzerda ochish:
```
http://127.0.0.1:8000
```

## Admin Panel

Admin panelga kirish:
```
http://127.0.0.1:8000/admin
```

Bu yerdan videolar qo'shishingiz, tahrirlashingiz va o'chirishingiz mumkin.

## Video qo'shish

1. Admin panelga kiring
2. "Videolar" bo'limiga o'ting
3. "Video qo'shish" tugmasini bosing
4. Video ma'lumotlarini kiriting:
   - **Nomi** - Video nomi
   - **Video fayl** - Kompyuterdan video fayl yuklash (MP4, WebM, OGG formatlar qo'llab-quvvatlanadi)
   - **Video URL** - Yoki YouTube yoki boshqa URL (ixtiyoriy, agar fayl yuklamasangiz)
   - **Ijrochi** - Ijrochi nomi (ixtiyoriy)
   - **Tavsif** - Video haqida ma'lumot (ixtiyoriy)
   - **Rasm** - Video uchun rasm (ixtiyoriy)
   - **Davomiyligi** - Video davomiyligi (ixtiyoriy)

**Eslatma:** Video fayl yoki URL dan birini tanlang. Agar ikkalasi ham bo'lsa, video fayl ustuvor bo'ladi.

## Video fayl yuklash

Sayt endi video fayllarni to'g'ridan-to'g'ri yuklash va ko'rsatish imkoniyatiga ega:

- **Qo'llab-quvvatlanadigan formatlar:** MP4, WebM, OGG
- **Video fayl yuklash:** Admin panel orqali kompyuterdan video fayl yuklashingiz mumkin
- **Yuklab olish:** Saytda videolarni yuklab olish funksiyasi mavjud
- **HTML5 Player:** Video fayllar HTML5 video player orqali ko'rsatiladi

## Eslatma

- Video fayl yoki URL dan birini tanlang
- Katta video fayllar uchun server xotirasi yetarli bo'lishi kerak
- Production muhitida video fayllar uchun CDN yoki maxsus media server ishlatish tavsiya etiladi

## Texnologiyalar

- Django 4.2+
- Python 3.8+
- HTML/CSS/JavaScript
- SQLite (development uchun)

