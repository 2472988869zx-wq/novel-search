from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()

class Novel(Base):
    __tablename__ = "novels"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), index=True, nullable=False)
    author = Column(String(200), index=True)
    platform = Column(String(50), index=True)  # weibo, xiaohongshu
    plot_summary = Column(Text)
    recommendation = Column(Text)
    search_count = Column(Integer, default=0)
    source_url = Column(String(1000))
    cover_image = Column(String(1000))
    keywords = Column(Text)  # JSON 格式存储关键词
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    search_score = Column(Float, default=0.0)  # 搜索热度评分

class SearchHistory(Base):
    __tablename__ = "search_history"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String(500), index=True, nullable=False)
    query_type = Column(String(50))  # plot, keyword, author
    status = Column(String(50), default="pending")  # pending, searching, completed, failed
    results_count = Column(Integer, default=0)
    platforms = Column(String(200))  # JSON 格式
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)

class SearchQueue(Base):
    __tablename__ = "search_queue"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String(500), nullable=False)
    query_type = Column(String(50))
    platforms = Column(String(200))
    status = Column(String(50), default="pending")  # pending, processing, done
    priority = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

# SQLite 数据库文件路径
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./novels.db")

# 创建引擎
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()