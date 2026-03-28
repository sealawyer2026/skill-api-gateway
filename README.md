# API聚合网关

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/sealawyer2026/skill-api-gateway)

> 统一AI接口入口，兼容OpenAI API格式

## 🎯 简介

API聚合网关提供统一的OpenAI兼容接口，支持多个AI提供商的无缝切换，内置负载均衡和响应缓存。

## ✨ 功能特性

- 🔌 **统一接口** - OpenAI API格式兼容
- 🔄 **智能路由** - 自动选择最优提供商
- 💾 **响应缓存** - 减少重复调用成本
- 🏥 **健康检查** - 自动故障转移
- 📊 **实时监控** - 网关状态统计

## 🚀 快速开始

```bash
# 安装
pip install -r requirements.txt

# 配置API密钥
export OPENAI_API_KEY="your-key"
export MOONSHOT_API_KEY="your-key"

# 列出可用模型
python main.py list

# 查看网关统计
python main.py stats

# 发送请求
python main.py chat --model gpt-4o --message "你好"
```

## 💡 使用示例

### 列出可用模型

```bash
$ python main.py list

📋 可用模型 (9 个)
------------------------------------------------------------
模型ID                         提供商
------------------------------------------------------------
gpt-4o                         OpenAI
gpt-4o-mini                    OpenAI
gpt-3.5-turbo                  OpenAI
kimi-k2                        Moonshot
kimi-k2-5                      Moonshot
doubao-pro                     ByteDance
doubao-lite                    ByteDance
```

### 网关统计

```bash
$ python main.py stats

📊 网关统计
----------------------------------------
   提供商数量: 3
   健康提供商: 3
   总模型数: 9
   缓存大小: 23
```

### 发送聊天请求

```bash
$ python main.py chat --model gpt-4o --message "你好"

🤖 聊天请求
----------------------------------------
   模型: gpt-4o
   路由到: OpenAI
   消息: 你好

💬 响应:
   我是 gpt-4o，收到你的消息: 你好
```

## 🔧 配置

编辑 `config.json`：

```json
{
  "providers": [
    {
      "id": "openai",
      "name": "OpenAI",
      "base_url": "https://api.openai.com/v1",
      "env_key": "OPENAI_API_KEY",
      "models": ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"]
    }
  ],
  "routing": {
    "strategy": "round_robin"
  },
  "cache": {
    "enabled": true,
    "ttl": 300
  }
}
```

## 🌐 API端点

启动HTTP服务器后：

```bash
POST /v1/chat/completions
Content-Type: application/json

{
  "model": "gpt-4o",
  "messages": [{"role": "user", "content": "你好"}]
}
```

## 🔗 生态集成

- **Token消费优选师** - 每次调用前选择最优模型
- **Token预算管家** - 监控网关消费
- **Token智能监控** - 实时监控网关状态

## 📄 License

MIT License
