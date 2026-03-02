import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import uuid
import time
from typing import List, Dict, Any

class MemoryCore:
    def __init__(self, persist_directory: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(name="rak_memory")
        # 加载轻量级边缘嵌入模型
        self.model = SentenceTransformer('all-MiniLM-L6-v2') 
        print("记忆核心已初始化 (ChromaDB + SentenceTransformer)")

    def add_memory(self, text: str, metadata: Dict[str, Any] = None):
        """添加新记忆 (文本块) 到向量库"""
        if metadata is None:
            metadata = {}
        
        metadata["timestamp"] = time.time()
        
        embedding = self.model.encode(text).tolist()
        doc_id = str(uuid.uuid4())
        
        self.collection.add(
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id

    def search_memory(self, query: str, n_results: int = 5):
        """基于语义相似度检索记忆"""
        query_embedding = self.model.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results

    def clear_memory(self):
        self.client.delete_collection("rak_memory")
        self.collection = self.client.get_or_create_collection(name="rak_memory")

# 单例模式
memory_core = MemoryCore()
