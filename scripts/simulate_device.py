import asyncio
from faststream.mqtt import MqttBroker
import json
import time
import random

async def main():
    broker = MqttBroker("localhost")
    await broker.connect()
    
    device_id = f"device_{random.randint(1000, 9999)}"
    topic = f"rakflow/device/{device_id}"
    
    print(f"正在模拟设备 {device_id}...")
    
    # 1. 正常遥测
    payload = {
        "temperature": 25.5 + random.random(),
        "humidity": 60 + random.random(),
        "timestamp": time.time(),
        "type": "telemetry"
    }
    await broker.publish(json.dumps(payload), topic)
    print(f"已发送遥测数据: {payload}")
    
    # 2. 告警
    alert_payload = {
        "temperature": 85.0,
        "timestamp": time.time(),
        "type": "alert",
        "message": "检测到过热!",
        "priority": "high"
    }
    await broker.publish(json.dumps(alert_payload), topic)
    print(f"已发送告警: {alert_payload}")
    
    await broker.close()

if __name__ == "__main__":
    asyncio.run(main())
