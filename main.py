#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API聚合网关 - CLI入口
API Gateway CLI

统一AI接口入口，兼容OpenAI API格式
"""

import argparse
import json
import sys

from gateway import APIGateway, Request, get_gateway


def print_header():
    """打印标题"""
    print("""
╔══════════════════════════════════════════════╗
║     API聚合网关 v1.0.0                       ║
║     统一AI接口入口                           ║
╚══════════════════════════════════════════════╝
""")


def cmd_list(args):
    """列出可用模型"""
    gateway = get_gateway(args.config)
    models = gateway.get_available_models()
    
    print(f"📋 可用模型 ({len(models)} 个)")
    print("-" * 60)
    print(f"{'模型ID':<30} {'提供商':<20}")
    print("-" * 60)
    
    for m in models:
        print(f"{m['id']:<30} {m['provider']:<20}")


def cmd_stats(args):
    """显示网关统计"""
    gateway = get_gateway(args.config)
    stats = gateway.get_stats()
    
    print("📊 网关统计")
    print("-" * 40)
    print(f"   提供商数量: {stats['providers']}")
    print(f"   健康提供商: {stats['healthy_providers']}")
    print(f"   总模型数: {stats['total_models']}")
    print(f"   缓存大小: {stats['cache_size']}")


def cmd_chat(args):
    """聊天接口"""
    gateway = get_gateway(args.config)
    
    # 路由请求
    provider = gateway.route_request(args.model)
    
    if not provider:
        print(f"❌ 没有可用的提供商支持模型: {args.model}")
        return
    
    print(f"🤖 聊天请求")
    print("-" * 40)
    print(f"   模型: {args.model}")
    print(f"   路由到: {provider.name}")
    print(f"   消息: {args.message}")
    print()
    
    # 模拟响应
    print(f"💬 响应:")
    print(f"   我是 {args.model}，收到你的消息: {args.message}")
    print()
    print("   (实际使用需要配置API密钥)")


def main():
    """主入口"""
    parser = argparse.ArgumentParser(
        description="API聚合网关 - 统一AI接口入口",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 列出可用模型
  python main.py list
  
  # 查看网关统计
  python main.py stats
  
  # 发送聊天请求
  python main.py chat --model gpt-4o --message "你好"

支持的提供商:
  - OpenAI (GPT-4/GPT-3.5)
  - Moonshot (Kimi)
  - ByteDance (豆包)

路由策略:
  - round_robin: 轮询
  - random: 随机
  - cost_first: 成本优先

API格式:
  兼容OpenAI API格式
        """
    )
    
    parser.add_argument('--version', action='version', version='API聚合网关 v1.0.0')
    parser.add_argument('--config', default='config.json', help='配置文件路径')
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # list 命令
    subparsers.add_parser('list', help='列出可用模型')
    
    # stats 命令
    subparsers.add_parser('stats', help='网关统计')
    
    # chat 命令
    chat_parser = subparsers.add_parser('chat', help='聊天请求')
    chat_parser.add_argument('--model', required=True, help='模型名称')
    chat_parser.add_argument('--message', '-m', required=True, help='消息内容')
    
    args = parser.parse_args()
    
    if not args.command:
        print_header()
        parser.print_help()
        sys.exit(0)
    
    try:
        if args.command == 'list':
            cmd_list(args)
        elif args.command == 'stats':
            cmd_stats(args)
        elif args.command == 'chat':
            cmd_chat(args)
    except KeyboardInterrupt:
        print("\n\n操作已取消")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
