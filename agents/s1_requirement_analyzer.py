"""
System 1: Requirement Analyzer Agent (Mock版本)

职责：解析用户需求，生成结构化需求文档
Mock阶段：返回固定格式的JSON输出
"""

import json
import random
from typing import Dict, Any
from core.state import GraphState


class RequirementAnalyzerAgent:
    """
    需求解析Agent
    
    Mock实现：根据关键词匹配返回预设的模板
    """
    
    # Mock模板库
    MOCK_TEMPLATES = {
        "default": {
            "page_name": "贷款申请表",
            "page_type": "form",
            "description": "标准个人贷款申请页面",
            "target_user": "个人客户",
            "sections": [
                {
                    "title": "个人信息",
                    "fields": [
                        {"name": "customer_name", "label": "姓名", "type": "text", "required": True},
                        {"name": "phone", "label": "手机号码", "type": "tel", "required": True},
                        {"name": "id_card", "label": "身份证号", "type": "text", "required": True}
                    ]
                },
                {
                    "title": "贷款信息",
                    "fields": [
                        {"name": "loan_amount", "label": "贷款金额", "type": "number", "required": True, "unit": "元"},
                        {"name": "loan_term", "label": "贷款期限", "type": "select", "required": True, "options": ["12期", "24期", "36期"]}
                    ]
                }
            ],
            "actions": [
                {"type": "submit", "label": "提交申请", "primary": True}
            ]
        },
        "车辆": {
            "page_name": "车辆贷款申请",
            "page_type": "form",
            "description": "包含车辆信息的贷款申请",
            "vehicle_related": True,
            "sections": [
                {
                    "title": "车辆信息",
                    "fields": [
                        {"name": "vehicle_type", "label": "车辆类型", "type": "radio", "required": True, "options": ["新车", "二手车"]},
                        {"name": "brand", "label": "品牌", "type": "select", "required": True},
                        {"name": "model", "label": "车型", "type": "text", "required": True},
                        {"name": "vehicle_price", "label": "车辆价格", "type": "number", "required": True, "unit": "元"}
                    ]
                }
            ]
        },
        "企业": {
            "page_name": "企业贷款申请",
            "page_type": "enterprise_form",
            "description": "企业客户贷款申请",
            "target_user": "企业客户",
            "sections": [
                {
                    "title": "企业信息",
                    "fields": [
                        {"name": "company_name", "label": "企业名称", "type": "text", "required": True},
                        {"name": "business_license", "label": "营业执照号", "type": "text", "required": True}
                    ]
                }
            ]
        },
        "计算器": {
            "page_name": "还款计算器",
            "page_type": "calculator",
            "description": "贷款还款计算工具",
            "sections": [
                {
                    "title": "计算参数",
                    "fields": [
                        {"name": "amount", "label": "贷款金额", "type": "number", "required": True},
                        {"name": "rate", "label": "年利率", "type": "number", "required": True}
                    ]
                }
            ]
        }
    }
    
    def analyze(self, requirement: str) -> Dict[str, Any]:
        """
        解析需求（Mock实现）
        
        实际实现中会调用LLM，Mock阶段用关键词匹配
        """
        requirement_lower = requirement.lower()
        
        # 关键词匹配
        if any(kw in requirement_lower for kw in ["企业", "公司", "营业执照"]):
            template = self.MOCK_TEMPLATES["企业"]
        elif any(kw in requirement_lower for kw in ["车", "vehicle", "brand", "车型"]):
            template = self.MOCK_TEMPLATES["车辆"]
        elif any(kw in requirement_lower for kw in ["计算", "计算器", "还款", "月供"]):
            template = self.MOCK_TEMPLATES["计算器"]
        else:
            template = self.MOCK_TEMPLATES["default"]
        
        # 添加元数据
        result = {
            **template,
            "raw_requirement": requirement,
            "parsed_at": "2026-03-16T00:00:00Z",
            "confidence": random.uniform(0.75, 0.95)
        }
        
        return result


# LangGraph节点函数
def requirement_analyzer_node(state: GraphState) -> GraphState:
    """
    LangGraph节点：需求解析
    
    输入：state["input_requirement"]
    输出：state["s1_requirement_analysis"]
    """
    print(f"\n🔍 [S1] Requirement Analyzer 开始解析...")
    print(f"   输入: {state['input_requirement'][:50]}...")
    
    agent = RequirementAnalyzerAgent()
    analysis = agent.analyze(state["input_requirement"])
    
    print(f"   输出: 识别为 '{analysis['page_name']}' 类型")
    print(f"   置信度: {analysis['confidence']:.2%}")
    
    return {
        **state,
        "s1_requirement_analysis": analysis
    }
