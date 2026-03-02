import redis.asyncio as redis
from app.config import settings

class RedisClient:
    redis: redis.Redis = None

    async def connect(self):
        self.redis = redis.from_url(settings.REDIS_URL, encoding="utf-8", decode_responses=True)
        print("Redis 已连接")

    async def close(self):
        if self.redis:
            await self.redis.close()
            print("Redis 连接已关闭")

    async def set_cache(self, key: str, value: str, expire: int = 3600):
        await self.redis.set(key, value, ex=expire)

    async def get_cache(self, key: str):
        return await self.redis.get(key)

redis_client = RedisClient()
