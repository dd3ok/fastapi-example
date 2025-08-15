from sqlalchemy import Column, Integer, String
from .base import Base  # 방금 만든 base.py 파일에서 Base를 가져옵니다.

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=True)
    hashed_password = Column(String, nullable=False)