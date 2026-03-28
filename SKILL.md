---
name: api-gateway
description: API Gateway - Unified AI API entry point compatible with OpenAI API format. Multi-provider routing with load balancing and caching.
---

# API聚合网关

统一AI接口入口，兼容OpenAI API格式

## 功能

- ✅ 统一OpenAI兼容接口
- ✅ 多平台透明切换
- ✅ 智能路由 (轮询/随机/成本优先)
- ✅ 响应缓存
- ✅ 健康检查

## 使用

```bash
# 列出可用模型
python main.py list

# 查看网关统计
python main.py stats

# 发送聊天请求
python main.py chat --model gpt-4o --message "你好"
```

## 支持的提供商

| 提供商 | 模型 |
|--------|------|
| OpenAI | GPT-4o, GPT-4o-mini, GPT-3.5 |
| Moonshot | Kimi-K2, Kimi-K2.5 |
| ByteDance | 豆包Pro, 豆包Lite |

## 配置

```json
{
  "routing": {
    "strategy": "round_robin"
  },
  "cache": {
    "enabled": true,
    "ttl": 300
  }
}
```
