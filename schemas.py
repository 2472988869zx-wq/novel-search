from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class NovelBase(BaseModel):
    title: str
    author: Optional[str] = None
    platform: str
    plot_summary: Optional[str] = None
    recommendation: Optional[str] = None
    source_url: Optional[str] = None
    cover_image: Optional[str] = None
    keywords: Optional[str] = None

class NovelCreate(NovelBase):
    pass

class NovelResponse(NovelBase):
    id: int
    search_count: int
    created_at: datetime
    updated_at: datetime
    search_score: float

    class Config:
        from_attributes = True

class SearchResult(BaseModel):
    novel: NovelResponse
    relevance_score: float = 0.0

class SearchRequest(BaseModel):
    query: str = Field(..., description="搜索关键词")
    query_type: str = Field(default="keyword", description="搜索类型: plot, keyword, author")
    platforms: Optional[List[str]] = Field(default=["weibo", "xiaohongshu"], description="平台列表")
    use_cache: bool = Field(default=True, description="是否使用缓存")

class SearchStatusResponse(BaseModel):
    id: int
    status: str
    query: str
    results_count: int = 0
    platforms: List[str]
    created_at: datetime
    completed_at: Optional[datetime] = None
    results: List[NovelResponse] = []