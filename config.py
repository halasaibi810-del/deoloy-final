import os
from urllib.parse import urlparse

# ==============================================
#  إعداد قاعدة البيانات — يدعم Render + Clever Cloud + محلي
# ==============================================

# الأولوية 1: رابط كامل MYSQL_URL (Railway / Render)
MYSQL_URL = os.getenv("MYSQL_URL") or os.getenv("DATABASE_URL")

if MYSQL_URL and MYSQL_URL.startswith("mysql"):
    db = urlparse(MYSQL_URL)
    DB_CONFIG = {
        "host":     db.hostname,
        "user":     db.username,
        "password": db.password,
        "database": db.path.lstrip("/"),
        "port":     db.port or 3306,
        "charset":  "utf8mb4",
    }

# الأولوية 2: متغيرات منفصلة (Clever Cloud / Render env vars)
else:
    DB_CONFIG = {
        "host":     os.getenv("MYSQLHOST",     os.getenv("MYSQL_ADDON_HOST",     "127.0.0.1")),
        "user":     os.getenv("MYSQLUSER",     os.getenv("MYSQL_ADDON_USER",     "root")),
        "password": os.getenv("MYSQLPASSWORD", os.getenv("MYSQL_ADDON_PASSWORD", "")),
        "database": os.getenv("MYSQLDATABASE", os.getenv("MYSQL_ADDON_DB",       "charity")),
        "port":     int(os.getenv("MYSQLPORT", os.getenv("MYSQL_ADDON_PORT",     "3306"))),
        "charset":  "utf8mb4",
    }

# ==============================================
#  إعداد Flask
# ==============================================
APP_SECRET_KEY = os.getenv("SECRET_KEY", "charity_secret_key_2024_change_me")
APP_HOST       = "0.0.0.0"
APP_PORT       = int(os.getenv("PORT", 5000))
APP_DEBUG      = False
