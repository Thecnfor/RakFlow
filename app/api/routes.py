from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from app.core.memory import memory_core
from app.db.redis import redis_client
from app.db.mongodb import mongo

router = APIRouter()

class MemoryItem(BaseModel):
    content: str
    metadata: Dict[str, Any] = {}

class QueryItem(BaseModel):
    query: str
    limit: int = 5

@router.post("/memory", response_model=Dict[str, str])
async def add_memory(item: MemoryItem):
    """添加新记忆到系统"""
    doc_id = memory_core.add_memory(item.content, item.metadata)
    return {"id": doc_id, "status": "已存储"}

@router.post("/rag/query", response_model=Dict[str, Any])
async def query_rag(item: QueryItem):
    """基于语义检索相关记忆 (RAG)"""
    results = memory_core.search_memory(item.query, item.limit)
    return {"results": results}

@router.get("/kv/{key}")
async def get_kv(key: str):
    """获取 Redis KV 缓存值"""
    val = await redis_client.get_cache(key)
    if not val:
        raise HTTPException(status_code=404, detail="键未找到")
    return {"key": key, "value": val}

@router.post("/kv/{key}")
async def set_kv(key: str, value: str, expire: int = 3600):
    """设置 Redis KV 缓存值"""
    await redis_client.set_cache(key, value, expire)
    return {"status": "ok", "key": key}

@router.get("/prompts")
async def list_prompts():
    """列出所有中心化提示词 (MongoDB)"""
    if not mongo.db:
        return {"error": "数据库未连接"}
    prompts = await mongo.db.prompts.find().to_list(100)
    for p in prompts:
        p["_id"] = str(p["_id"])
    return prompts

@router.post("/prompts")
async def create_prompt(name: str, template: str, description: str = None):
    """创建新的提示词模板"""
    if not mongo.db:
        return {"error": "数据库未连接"}
    result = await mongo.db.prompts.insert_one({
        "name": name,
        "template": template,
        "description": description
    })
    return {"id": str(result.inserted_id), "name": name}
