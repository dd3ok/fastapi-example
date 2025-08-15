from logging.config import fileConfig
import os
import sys
import re # 정규식 모듈 import

# 루트 경로를 sys.path에 추가
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, BASE_DIR)

from sqlalchemy import engine_from_config, pool
from alembic import context

# Pydantic 설정
from app.core.config import settings
from app.models.base import Base
import app.models.user  # 모든 모델 import

config = context.config

# --- START: 비동기/동기 호환을 위한 핵심 수정 ---
# 설정 파일에서 비동기 DB URL 가져오기
async_db_url = settings.DATABASE_URL

# Alembic을 위한 동기 방식 DB URL 생성
# "sqlite+aiosqlite" 부분을 "sqlite"로 변경합니다.
sync_db_url = re.sub(r'^\s*sqlite\s*\+\s*aiosqlite', 'sqlite', async_db_url)

# Alembic이 동기 방식 URL을 사용하도록 설정
config.set_main_option("sqlalchemy.url", sync_db_url)
# --- END: 핵심 수정 ---


target_metadata = Base.metadata

def run_migrations_offline():
    # 오프라인 모드에서는 동기 URL을 사용합니다.
    context.configure(url=config.get_main_option("sqlalchemy.url"), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()