from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.mqtt import broker
from app.db.mongodb import mongo
from app.db.mysql import init_mysql
from app.db.redis import redis_client
from app.api.routes import router
import logging
import asyncio

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rakflow.main")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("RakFlow 边缘中枢启动中...")
    
    # 1. 连接数据库
    try:
        await mongo.connect()
        await redis_client.connect()
        # await init_mysql() # MySQL 准备好后取消注释
    except Exception as e:
        logger.error(f"数据库连接失败: {e}")

    # 2. 启动 MQTT 代理
    task = asyncio.create_task(broker.start())
    
    yield
    
    # 3. 优雅停机
    await broker.close()
    await mongo.close()
    await redis_client.close()
    logger.info("RakFlow 边缘中枢已停止。")

app = FastAPI(title="RakFlow 边缘 AIoT 中枢", lifespan=lifespan)

# 挂载 API 路由
app.include_router(router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"status": "运行中", "service": "RakFlow 边缘中枢", "docs": "/docs"}
