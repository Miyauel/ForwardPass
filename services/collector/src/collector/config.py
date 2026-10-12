import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv

SERVICE_DIR = Path(__file__).resolve().parents[2]
ROOT = Path(os.environ.get("FP_ROOT", SERVICE_DIR.parents[1]))

load_dotenv(ROOT / ".env")

CONTENT_DIR = ROOT / "content"
RAW_DIR = CONTENT_DIR / "raw"
NEWS_DIR = CONTENT_DIR / "news"
ITEMS_DIR = CONTENT_DIR / "items"  # 항목별 상세 페이지
SOURCES_FILE = SERVICE_DIR / "sources.yaml"
PROVIDERS_FILE = SERVICE_DIR / "providers.yaml"

KST = timezone(timedelta(hours=9))

# 배포된 사이트 주소 (텔레그램 알림 링크용)
SITE_URL = os.environ.get("FP_SITE_URL", "https://forward-pass-theta.vercel.app")

# 이 시간보다 오래된 항목은 버린다 (날짜 없는 항목은 중복 제거에 맡김)
MAX_AGE_HOURS = int(os.environ.get("FP_MAX_AGE_HOURS", "36"))
# 최근 며칠치 raw 파일의 URL과 비교해 중복 제거
DEDUPE_DAYS = int(os.environ.get("FP_DEDUPE_DAYS", "7"))
# 여러 작성 주체가 보태도 하루 다이제스트가 너무 길어지지 않게
MAX_DAILY_ENTRIES = int(os.environ.get("FP_MAX_DAILY_ENTRIES", "30"))


def today_kst() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d")
