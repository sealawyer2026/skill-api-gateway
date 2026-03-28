#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API聚合网关 - 统一AI接口入口
API Gateway - Unified AI API Entry

兼容OpenAI API格式，支持多平台透明切换
"""

import json
import time
import hashlib
from typing import Dict, List, Optional, Any, AsyncGenerator
from dataclasses import dataclass
from enum import Enum


class RoutingStrategy(Enum):
    """路由策略"""
    ROUND_ROBIN = "round_robin"
    RANDOM = "random"
    COST_FIRST = "cost_first"


@dataclass
class Provider:
    """提供商配置"""
    id: str
    name: str
    base_url: str
    api_key: str
    models: List[str]
    healthy: bool = True
    last_check: float = 0


@dataclass
class Request:
    """请求对象"""
    model: str
    messages: List[Dict]
    temperature: float = 0.7
    max_tokens: Optional[int] = None
    stream: bool = False


@dataclass
class Response:
    """响应对象"""
    id: str
    model: str
    content: str
    tokens_input: int
    tokens_output: int
    latency_ms: int
    provider: str


class APIGateway:
    """API聚合网关"""
    
    def __init__(self, config_path: str = "config.json"):
        """初始化"""
        self.config = self._load_config(config_path)
        self.providers: Dict[str, Provider] = {}
        self.cache: Dict[str, Any] = {}
        self.request_count = 0
        
        self._load_providers()
    
    def _load_config(self, path: str) -> Dict:
        """加载配置"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._default_config()
    
    def _default_config(self) -> Dict:
        """默认配置"""
        return {
            "providers": [],
            "routing": {"strategy": "round_robin"}
        }
    
    def _load_providers(self):
        """加载提供商"""
        import os
        
        for p in self.config.get("providers", []):
            api_key = os.getenv(p.get("env_key", ""), "")
            if api_key:
                self.providers[p["id"]] = Provider(
                    id=p["id"],
                    name=p["name"],
                    base_url=p["base_url"],
                    api_key=api_key,
                    models=p.get("models", [])
                )
    
    def get_available_models(self) -> List[Dict]:
        """获取可用模型列表"""
        models = []
        for provider in self.providers.values():
            for model in provider.models:
                models.append({
                    "id": model,
                    "provider": provider.name,
                    "provider_id": provider.id
                })
        return models
    
    def route_request(self, model: str) -> Optional[Provider]:
        """
        路由请求到提供商
        
        Args:
            model: 模型名称
        
        Returns:
            提供商对象
        """
        # 查找支持该模型的提供商
        candidates = [
            p for p in self.providers.values()
            if model in p.models and p.healthy
        ]
        
        if not candidates:
            return None
        
        strategy = self.config.get("routing", {}).get("strategy", "round_robin")
        
        if strategy == "round_robin":
            self.request_count = (self.request_count + 1) % len(candidates)
            return candidates[self.request_count]
        elif strategy == "random":
            import random
            return random.choice(candidates)
        else:
            return candidates[0]
    
    def get_cache_key(self, request: Request) -> str:
        """生成缓存键"""
        content = json.dumps({
            "model": request.model,
            "messages": request.messages,
            "temperature": request.temperature
        }, sort_keys=True)
        return hashlib.md5(content.encode()).hexdigest()
    
    def check_cache(self, request: Request) -> Optional[Response]:
        """检查缓存"""
        if not self.config.get("cache", {}).get("enabled", False):
            return None
        
        key = self.get_cache_key(request)
        cached = self.cache.get(key)
        
        if cached:
            ttl = self.config.get("cache", {}).get("ttl", 300)
            if time.time() - cached["timestamp"] < ttl:
                return cached["response"]
        
        return None
    
    def set_cache(self, request: Request, response: Response):
        """设置缓存"""
        if not self.config.get("cache", {}).get("enabled", False):
            return
        
        key = self.get_cache_key(request)
        self.cache[key] = {
            "timestamp": time.time(),
            "response": response
        }
        
        # 清理过期缓存
        max_size = self.config.get("cache", {}).get("max_size", 1000)
        if len(self.cache) > max_size:
            oldest = min(self.cache.items(), key=lambda x: x[1]["timestamp"])
            del self.cache[oldest[0]]
    
    def get_stats(self) -> Dict:
        """获取网关统计"""
        return {
            "providers": len(self.providers),
            "healthy_providers": sum(1 for p in self.providers.values() if p.healthy),
            "total_models": sum(len(p.models) for p in self.providers.values()),
            "cache_size": len(self.cache),
            "request_count": self.request_count
        }


def get_gateway(config_path: str = "config.json") -> APIGateway:
    """获取网关实例"""
    return APIGateway(config_path)
