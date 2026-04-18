# 🚀 دليل النشر المجاني — Render.com + Clever Cloud MySQL

## الخطوات (كل شيء مجاني 100%)

---

## 📦 الخطوة 1 — ارفع الكود على GitHub

1. روح على https://github.com وأنشئ حساب (مجاني)
2. اضغط "New repository" → اسمه `charity-app` → Public → Create
3. ارفع كل ملفات هذا الفولدر على المستودع

---

## 🗄️ الخطوة 2 — أنشئ قاعدة بيانات MySQL مجانية على Clever Cloud

1. روح على https://clever-cloud.com → Sign Up مجاني
2. بعد الدخول اضغط **Add an add-on** → اختر **MySQL**
3. اختر **DEV** (مجاني) → أكمل الإنشاء
4. افتح قاعدة البيانات الجديدة → اضغط **Environment variables**
5. احفظ هذه القيم:
   - `MYSQL_ADDON_HOST` = ...
   - `MYSQL_ADDON_USER` = ...
   - `MYSQL_ADDON_PASSWORD` = ...
   - `MYSQL_ADDON_DB` = ...
   - `MYSQL_ADDON_PORT` = ...

---

## 🌐 الخطوة 3 — انشر التطبيق على Render.com

1. روح على https://render.com → Sign Up بـ GitHub
2. اضغط **New** → **Web Service**
3. اختر مستودع `charity-app`
4. الإعدادات:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120`
5. اضغط **Environment Variables** وأضف:
   ```
   MYSQLHOST      = (قيمة MYSQL_ADDON_HOST من Clever Cloud)
   MYSQLUSER      = (قيمة MYSQL_ADDON_USER)
   MYSQLPASSWORD  = (قيمة MYSQL_ADDON_PASSWORD)
   MYSQLDATABASE  = (قيمة MYSQL_ADDON_DB)
   MYSQLPORT      = (قيمة MYSQL_ADDON_PORT)
   SECRET_KEY     = charity_super_secret_2024
   ```
6. اضغط **Create Web Service**

---

## 🔄 الخطوة 4 — نقل البيانات القديمة (اختياري)

إذا عندك بيانات في `charity.db` القديم:
- ارفع ملف `charity.db` مؤقتاً في الفولدر
- في Render Shell شغّل: `python migrate.py`

---

## ✅ النتيجة

تطبيقك سيكون متاحاً على رابط مثل:
`https://charity-app.onrender.com`

---

## ⚠️ ملاحظة مهمة

Render المجاني يوقف التطبيق بعد 15 دقيقة من عدم الاستخدام.
عند أول زيارة يأخذ ~30 ثانية ليرجع. هذا طبيعي في الخطة المجانية.

