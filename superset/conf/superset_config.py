REDIS_URL = "redis://redis:6379/0"

# -----------------------
# キャッシュ
# -----------------------
CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_URL": REDIS_URL,
    "CACHE_DEFAULT_TIMEOUT": 300,
}

FILTER_STATE_CACHE_CONFIG = CACHE_CONFIG
EXPLORE_FORM_DATA_CACHE_CONFIG = CACHE_CONFIG

# -----------------------
# セッション
# -----------------------
SESSION_TYPE = "redis"
SESSION_REDIS = REDIS_URL
SESSION_COOKIE_SECURE = False
SESSION_COOKIE_SAMESITE = "Lax"

# -----------------------
# SQL Lab結果キャッシュ（重要修正）
# -----------------------
RESULTS_BACKEND = None   # ←まず安定優先

# -----------------------
# 日本語
# -----------------------
BABEL_DEFAULT_LOCALE = "ja"
LANGUAGES = {
    "en": {"flag": "us", "name": "English"},
    "ja": {"flag": "jp", "name": "Japanese"},
}

# -----------------------
# 安定化
# -----------------------
SUPERSET_WEBSERVER_TIMEOUT = 300
WTF_CSRF_ENABLED = False

# -----------------------
# 追加安定化（重要）
# -----------------------
SQLALCHEMY_ENGINE_OPTIONS = {
    "pool_pre_ping": True,
    "pool_recycle": 3600,
}

SECRET_KEY = "ks9ocHUl64UwcwO+tP47pc211b5RoFmlve7z7DviARKa1904ohfN+p1y"
