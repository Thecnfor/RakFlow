# RakFlow

## 摘要
RakFlow 是一个面向边缘 AIoT 的中枢系统，旨在以统一的语义与记忆层统摄边缘设备的 MQTT 数据流、快速键值缓存、结构化与非结构化存储，以及基于 RAG 的长期记忆检索。系统面向“永生记忆、具身智能、自治协同”的场景，强调低延迟感知、持续记忆增强与可演化提示词治理。

## 研究动机与问题定义
传统边缘系统往往在“事件流处理、知识长期化、智能体提示治理”之间缺乏一致的语义基础与记忆层，导致如下问题：
- 边缘事件难以沉淀为可检索的长期语义记忆。
- 低延迟 KV 缓存与高维语义检索之间缺少统一管理与一致入口。
- 提示词生命周期缺乏中心化管理与上下文一致性保证。

RakFlow 以“统一记忆基座 + 多模态存储 + 可编排提示治理”为目标，提供一个可扩展的边缘中枢架构。

## 系统目标
- 统一 MQTT 设备遥测与告警流的中枢接入。
- 构建高效的 KV 热缓存与语义 RAG 记忆数据库。
- 建立提示词中心化管理与可追溯模板治理能力。
- 支持边缘自治与长时记忆演化（“永生智能”）。

## 架构概述
RakFlow 采用“数据流—记忆层—控制面”三层结构：
- 数据流层：MQTT 设备遥测接入与事件解析。
- 记忆层：MongoDB 热数据 + Redis KV + ChromaDB 语义记忆。
- 控制面：RESTful API 提供记忆写入、检索与提示词治理入口。

## 主要功能
- MQTT 设备流统一接入与告警捕获。
- 语义记忆存储与检索（RAG）。
- 高速 KV 缓存能力。
- 中心化提示词模板管理。
- 可扩展数据库与算法模块。

## 技术栈
- FastAPI：API 控制面与服务编排。
- FastStream：MQTT 消息订阅与中间件。
- MongoDB：遥测与事件热数据存储。
- Redis：高速 KV 缓存。
- MySQL：结构化管理数据（可选启用）。
- ChromaDB + SentenceTransformers：语义记忆向量库与嵌入模型。

## 目录结构
```
RakFlow/
├── app/
│   ├── main.py              # 服务入口
│   ├── config.py            # 配置管理
│   ├── core/
│   │   ├── memory.py        # 记忆与 RAG 核心
│   │   └── mqtt.py          # MQTT 处理逻辑
│   ├── db/                  # 数据库连接模块
│   └── api/                 # REST API
├── scripts/
│   └── simulate_device.py   # 设备模拟脚本
├── .env                     # 环境变量
└── pyproject.toml
```

## 安装与运行
### 1. 环境与依赖
本项目使用 uv 进行依赖管理。

### 2. 启动服务
```bash
uv run main.py
```
服务启动后，API 文档位于：`http://localhost:8000/docs`

### 3. 模拟设备数据
```bash
uv run scripts/simulate_device.py
```

## API 概览
- `POST /api/v1/memory`：写入记忆。
- `POST /api/v1/rag/query`：语义检索记忆。
- `GET /api/v1/kv/{key}`：查询 KV 缓存。
- `POST /api/v1/kv/{key}`：写入 KV 缓存。
- `GET /api/v1/prompts`：获取提示词模板列表。
- `POST /api/v1/prompts`：创建提示词模板。

## 数据库配置
请在 `.env` 文件中配置 MongoDB、MySQL、Redis 连接信息，默认结构如下：
```
MONGO_URI=
MYSQL_URI=
REDIS_URL=
```

## 学术意义与可扩展性
RakFlow 在边缘智能系统中探索“持续记忆演化”的工程实现路径，为 AIoT 的长期自治与多智能体协作提供了统一语义基座。其架构具备如下可扩展方向：
- 自适应记忆压缩与遗忘策略。
- 面向领域知识库的增量 RAG 管线。
- 事件因果图与具身智能闭环控制。