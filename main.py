#!/usr/bin/env python3
"""
Project Hermes - CLI入口

使用示例：
    python main.py run "创建一个贷款申请表"
    python main.py run "创建一个企业客户信息录入页面"
"""

import asyncio
import argparse
import json
from pathlib import Path

from core.graph import run_pipeline
from core.state import create_initial_state


def print_result(result: dict):
    """格式化输出结果"""
    print("\n" + "="*60)
    print("✅ 执行完成")
    print("="*60)
    
    status = result.get("status", "unknown")
    print(f"\n状态: {status}")
    
    if status == "completed":
        code_files = result.get("output_final_code", {})
        print(f"\n生成文件 ({len(code_files)} 个):")
        for filename, content in code_files.items():
            print(f"\n📄 {filename}")
            print("-" * 40)
            # 只显示前20行
            lines = content.split("\n")[:20]
            for line in lines:
                print(line)
            if len(content.split("\n")) > 20:
                print("... (共 {} 行)".format(len(content.split("\n"))))
    
    elif status == "failed":
        print(f"\n❌ 错误: {result.get('error_message', '未知错误')}")
    
    # 保存到文件
    output_dir = Path("./output/generated_code")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if result.get("output_final_code"):
        for filename, content in result["output_final_code"].items():
            filepath = output_dir / filename
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"\n💾 已保存: {filepath}")
    
    # 保存完整结果
    report_path = output_dir / "result.json"
    # 只保存可序列化的数据
    serializable_result = {
        "status": result.get("status"),
        "s1_requirement_analysis": result.get("s1_requirement_analysis"),
        "s1_review_count": result.get("s1_review_count"),
        "output_files": list(result.get("output_final_code", {}).keys()) if result.get("output_final_code") else [],
        "error_message": result.get("error_message")
    }
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(serializable_result, f, ensure_ascii=False, indent=2)
    print(f"💾 执行报告: {report_path}")


async def main():
    parser = argparse.ArgumentParser(
        description="Project Hermes - UI-to-Code Multi-Agent System"
    )
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # run命令
    run_parser = subparsers.add_parser("run", help="运行完整流程")
    run_parser.add_argument(
        "requirement",
        help="需求描述，例如：创建一个贷款申请表"
    )
    run_parser.add_argument(
        "--thread-id",
        help="线程ID（用于恢复执行）",
        default=None
    )
    
    # 解析参数
    args = parser.parse_args()
    
    if args.command == "run":
        print(f"🚀 Project Hermes")
        print(f"需求: {args.requirement}")
        print("-" * 60)
        
        result = await run_pipeline(args.requirement, args.thread_id)
        print_result(result)
    
    else:
        parser.print_help()


if __name__ == "__main__":
    asyncio.run(main())
