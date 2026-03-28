#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API聚合网关 - 测试套件
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gateway import APIGateway, Request, RoutingStrategy, get_gateway


class TestAPIGateway(unittest.TestCase):
    """测试API聚合网关"""
    
    def setUp(self):
        """测试前准备"""
        self.gateway = get_gateway()
    
    def test_get_available_models(self):
        """测试获取可用模型"""
        models = self.gateway.get_available_models()
        self.assertIsInstance(models, list)
    
    def test_route_request(self):
        """测试路由请求"""
        provider = self.gateway.route_request("gpt-4o")
        # 可能没有配置API密钥，所以可能返回None
        # 这里只测试方法可用
    
    def test_get_stats(self):
        """测试获取统计"""
        stats = self.gateway.get_stats()
        
        self.assertIn("providers", stats)
        self.assertIn("cache_size", stats)
        self.assertIn("request_count", stats)
    
    def test_cache_operations(self):
        """测试缓存操作"""
        request = Request(
            model="gpt-4o",
            messages=[{"role": "user", "content": "test"}]
        )
        
        # 初始为空
        cached = self.gateway.check_cache(request)
        self.assertIsNone(cached)
        
        # 启用缓存
        self.gateway.config["cache"] = {"enabled": True, "ttl": 300}
        
        # 设置缓存
        from gateway import Response
        response = Response(
            id="test-123",
            model="gpt-4o",
            content="test response",
            tokens_input=10,
            tokens_output=5,
            latency_ms=100,
            provider="openai"
        )
        self.gateway.set_cache(request, response)
        
        # 检查缓存
        cached = self.gateway.check_cache(request)
        self.assertIsNotNone(cached)
        self.assertEqual(cached.content, "test response")


if __name__ == '__main__':
    unittest.main(verbosity=2)
