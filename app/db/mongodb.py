from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

class MongoDB:
    client: AsyncIOMotorClient = None
    db = None

    async def connect(self):
        self.client = AsyncIOMotorClient(settings.MONGO_URI)
        self.db = self.client.get_default_database()
        print("MongoDB 已连接")

    async def close(self):
        if self.client:
            self.client.close()
            print("MongoDB 连接已关闭")

mongo = MongoDB()
