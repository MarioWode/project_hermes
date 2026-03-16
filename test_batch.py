#!/usr/bin/env python3
"""
批量测试20条模拟需求
"""

import asyncio
import json
from pathlib import Path

# 20条测试需求
TEST_REQUIREMENTS = [
    # 简单
    "客户想贷款买车，需要填个表，要姓名、电话、身份证号，还有想贷多少钱、分多少期还",
    "申请表上要加车的信息，什么品牌、型号、多少钱，还有是新车还是二手车",
    "要确认客户还得起钱，让他填工作单位、职位、月收入，还有工作了几年",
    "让客户填两个紧急联系人，姓名、关系、电话，以防找不到他的时候用",
    "让客户选首付比例，20%、30%、40%、50%，选了之后自动算出要贷多少钱",
    
    # 中等
    "做个问卷评估客户信用，问有没有房、有没有其他贷款、信用卡有没有逾期，还有学历",
    "如果是通过4S店申请的，要记录是哪个店、销售顾问是谁、店址在哪",
    "让客户声明贷款是用来干什么的，是买车、修车还是其他，还要承诺不用于违法用途",
    "如果客户资质不够，可以添加担保人，要填担保人的基本信息和关系",
    "让客户选要不要买贷款保险，有基本版、标准版、豪华版，每个版本保的不一样，价格也不一样",
    "要客户填居住地址和工作地址，两个地址要分开，还要有邮编",
    "让客户上传身份证正反面、驾照、还有工资流水或者收入证明PDF",
    
    # 复杂
    "整个贷款申请分三步：第一步填个人信息和车信息，第二步填工作和收入，第三步确认贷款方案并签名",
    "做一个计算器，客户输入车价、首付比例、贷款期限、年利率，自动算出月供、总利息、还款总额",
    "支持两个人一起申请贷款，比如夫妻联名。要分别填两个人的信息，还要指定主申请人和副申请人",
    "二手车贷款比较麻烦，要先评估车的价值，根据评估价确定能贷多少",
    "除了个人客户，还要支持企业买车贷款。要填企业信息、法人信息、企业经营情况",
    
    # 特殊
    "客户上传身份证后，系统自动识别姓名、身份证号、地址这些信息并填到表单里",
    "客户输入贷款金额的时候，要实时检查他的银行卡能不能支持这个额度",
    "申请表很长，客户可能填到一半就退出了。要支持保存进度，下次进来能从上次的地方继续填"
]

async def run_batch_test():
    """批量运行测试"""
    from core.graph import run_pipeline
    
    results = []
    output_dir = Path("./output/batch_test")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 60)
    print("🚀 批量测试开始")
    print("=" * 60)
    
    for i, requirement in enumerate(TEST_REQUIREMENTS, 1):
        print(f"\n[{i:02d}/20] {requirement[:40]}...")
        
        try:
            result = await run_pipeline(requirement)
            
            analysis = result.get("s1_requirement_analysis", {})
            page_type = analysis.get("page_type", "unknown")
            page_name = analysis.get("page_name", "unknown")
            
            test_result = {
                "id": f"S{i:03d}",
                "requirement": requirement,
                "page_type": page_type,
                "page_name": page_name,
                "status": result.get("status"),
                "confidence": analysis.get("confidence", 0),
                "files_generated": list(result.get("output_final_code", {}).keys()) if result.get("output_final_code") else []
            }
            results.append(test_result)
            
            status_icon = "✅" if result.get("status") == "completed" else "❌"
            print(f"   {status_icon} {page_name} ({page_type})")
            
        except Exception as e:
            print(f"   ❌ 错误: {str(e)}")
            results.append({
                "id": f"S{i:03d}",
                "requirement": requirement,
                "error": str(e)
            })
    
    # 保存结果
    report_path = output_dir / "batch_test_report.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    # 统计
    completed = sum(1 for r in results if r.get("status") == "completed")
    print(f"\n{'=' * 60}")
    print(f"📊 测试完成: {completed}/20 成功")
    print(f"💾 报告保存: {report_path}")
    print(f"{'=' * 60}")
    
    return results

if __name__ == "__main__":
    asyncio.run(run_batch_test())
