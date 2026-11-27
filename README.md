# EDUCATION UZ

Professional maktab navbatchilik, o‘quvchi, ustoz va ota-ona Telegram boti.

## Arxitektura

- `aiogram 3` — Telegram webhook/polling va inline menyular.
- `SQLAlchemy 2` — SQLAlchemy async ORM modeli.
- `SQLite + aiosqlite` — boshlang‘ich doimiy ma’lumotlar bazasi.
- `database.py` — ma’lumotlar bazasi sessiyasi va jadvallarni yaratish.
- `models.py` — users, schools, classes, students, teachers, parents, bog‘lanishlar, navbatchilik, xulq-atvor va bildirishnomalar modellari.
- `handlers/` — admin, ustoz, ota-ona va boshlang‘ich oqimlar.
- `keyboards/` — foydalanuvchi uchun o‘zbekcha inline menyular.
- `services/` — parol himoyasi va bildirishnomalar.

## Windows 11 da o‘rnatish

### 1. Python o‘rnating

Python 3.11 yoki yangirog‘ini python.org sahifasidan o‘rnating. O‘rnatish oynasida **Add Python to PATH** bandini belgilang.

### 2. Loyihani oching

Loyiha papkasiga terminal orqali kiring:

```bat
cd "c:\Users\user\Desktop\Новая папка\education_uz"
```

### 3. Avtomatik o‘rnatish

`install.bat` fayliga ikki marta bosing yoki terminaldan:

```bat
install.bat
```

Skript virtual muhit yaratadi, kutubxonalarni o‘rnatadi va `.env.example` asosida `.env` faylini nusxalaydi.

### 4. Bot tokenini oling

Telegramdagi `@BotFather` botiga `/newbot` yuboring. Berilgan tokenni nusxalang.

### 5. Telegram ID ni oling

`@userinfobot` yoki boshqa ishonchli Telegram ID botidan ID ni oling.

### 6. `.env` faylini tahrirlang

`.env.example` fayli asosidagi `.env` ichiga quyidagilarni yozing:

```env
BOT_TOKEN=haqiqiy_BotFather_tokeni
ADMIN_TELEGRAM_ID=haqiqiy_admin_telegram_id
DATABASE_URL=sqlite+aiosqlite:///./data/education.db
MAX_LOGIN_ATTEMPTS=5
```

DIQQAT: Bot tokenini hech qachon GitHubga yoki kodga yozmang.

### 7. Ishga tushiring

```bat
start.bat
```

yoki terminaldan:

```bat
venv\Scripts\activate
python bot.py
```

Terminalda `Start polling` holati ko‘rilsa, bot ishlayapti. To‘xtatish uchun terminalda `Ctrl+C` bosing.

## Birinchi ish tartibi

1. Admin Telegram akkaunti bilan botga `/start` yuboring.
2. **Maktab** bo‘limidan maktab nomini kiriting.
3. **Sinflar** bo‘limidan sinflarni yarating.
4. Sinfni tanlab o‘quvchilarni qo‘lda qo‘shing yoki Excel/CSV yuklang.
5. **Ustozlar** bo‘limidan ustoz login va parolini yarating.
6. Ustozni kerakli sinflarga biriktiring.
7. Ustoz Telegramidan `/start` bosib login va parol bilan kirsin.
8. Ota-ona botni `/start` qilib sinf, ro‘yxat raqami va farzand ismini tasdiqlaydi.
9. Admin **Bog‘lanish so‘rovlari** bo‘limida tasdiqlaydi yoki rad etadi.

## Excel/CSV formati

CSV misoli:

```csv
number,full_name
1,Aliyev Ali
2,Karimova Madina
```

XLSX birinchi ustun va satrda `number` va `full_name` sarlavhalari bo‘lishi kerak.

## Ma’lumotlar bazasi

SQLite fayli `data/education.db` ichida saqlanadi. Loyihani qayta ishga tushirsangiz ma’lumotlar saqlanadi.

## Xavfsizlik

- Ustoz parollari PBKDF2-SHA256 va tasodifiy salt bilan hash qilinadi.
- Ustoz loginlari faqat admin yaratadi.
- Telegram ID ustoz akkauntiga bir marta bog‘lanadi.
- Admin ID `.env` orqali belgilanadi.
- Ota-ona shaxsiy ma’lumotlarini faqat admin tasdiqlaganidan keyin ko‘radi.
- Noto‘g‘ri login urinishlari cheklanadi.

## PostgreSQL ga o‘tish

Kelajakda `DATABASE_URL` ni PostgreSQL async URLga o‘zgartiring, masalan:

```env
DATABASE_URL=postgresql+asyncpg://foydalanuvchi:parol@localhost:5432/education_uz
```

Keyin `asyncpg` kutubxonasini `requirements.txt` ga qo‘shib o‘rnating.
