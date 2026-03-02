from faststream import FastStream
from faststream.mqtt import MqttBroker
from app.db.mongodb import mongo
from app.core.memory import memory_core
import json
import logging
import asyncio

logger = logging.getLogger("rakflow.mqtt")

# 默认使用本地 Broker
broker = MqttBroker("localhost")
app = FastStream(broker)

@broker.subscriber("rakflow/device/{device_id}")
async def handle_telemetry(msg: str, device_id: str):
    """
    处理设备遥测数据
    Topic: rakflow/device/{device_id}
    Payload: JSON 字符串
    """
    try:
        if isinstance(msg, bytes):
            msg = msg.decode("utf-8")
            
        logger.info(f"收到设备 {device_id} 数据: {msg}")
        
        data = {}
        try:
            data = json.loads(msg)
        except json.JSONDecodeError:
            logger.warning(f"设备 {device_id} 发送了非 JSON 数据: {msg}")
            data = {"raw_payload": msg}

        # 1. 原始数据存入 MongoDB (热存储)
        if mongo.db:
            await mongo.db.telemetry.insert_one({
                "device_id": device_id,
                "payload": data,
                "timestamp": data.get("timestamp")
            })

        # 2. 关键事件存入长期记忆 (RAG)
        if data.get("type") == "alert" or data.get("priority") == "high":
            memory_text = f"设备 {device_id} 触发告警: {data.get('message', '未知告警')}"
            memory_core.add_memory(memory_text, metadata={"source": "mqtt", "device_id": device_id, "type": "alert"})
            logger.info(f"关键事件已存入记忆: {memory_text}")

    except Exception as e:
        logger.error(f"处理 MQTT 消息错误: {e}")

@app.after_startup
async def setup_mqtt():
    logger.info("MQTT 代理已连接，监听主题: rakflow/device/+")
