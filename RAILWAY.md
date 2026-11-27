# Railway orqali deploy

## 1. Node.js o‘rnating

https://nodejs.org sahifasidan **LTS** versiyasini o‘rnating. O‘rnatishni tugatib terminalni qayta oching.

Tekshiruv:

```powershell
node --version
npm --version
```

## 2. Railway CLI

```powershell
npm install -g @railway/cli
railway login
```

Login buyrugi brauzerni ochadi. Railway akkauntga kirish kerak.

## 3. Loyihani deploy qiling

```powershell
cd "C:\Users\user\Desktop\Новая папка\education_uz"
railway init
railway up
```

`railway init` da yangi loyiha yoki mavjud loyihani tanlang.

## 4. Railway Volume

Railway Dashboard’da:

1. Deploy qilingan service ni oching.
2. **Volumes** bo‘limidan volume qo‘shing.
3. Mount path: `/data`

Bu SQLite bazasi qayta deploydan keyin ham saqlanishini taʼminlaydi.

## 5. Environment Variables

Service → **Variables** bo‘limida:

```env
BOT_TOKEN=BotFather bergan bot tokeni
ADMIN_TELEGRAM_ID=adminning Telegram ID raqami
DATABASE_URL=sqlite+aiosqlite:////data/education.db
MAX_LOGIN_ATTEMPTS=5
```

`BOT_TOKEN` va `ADMIN_TELEGRAM_ID` ni Railway Variablesga kiriting. Tokenni `.env` yoki kodga qayta yozmang.

## 6. Worker ishga tushirish

Railway service **Deploy** bo‘limida konfiguratsiya avtomatik taniladi:

- Builder: Nixpacks
- Start command: `python bot.py`

Deploydan keyin **Logs** bo‘limida quyidagi xabarlar ko‘rinishi kerak:

- database xatolarsiz yaratilgan
- bot polling ishlayapti

## Muhim

- SQLite uchun Volume ulanishi majburiy.
- Service to‘xtasa bot Telegramga javob bermaydi.
- Railway bepul kreditlari tugashi mumkin; loyiha statusini Dashboard’dan kuzating.
- Agar bot tokeni avval `.env` ichida ochiq bo‘lsa, BotFather’da tokenni almashtirish tavsiya etiladi.
