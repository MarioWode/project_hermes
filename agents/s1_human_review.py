"""
System 1: Human Review Agent

职责：人工审核设计规格
使用LangGraph的interrupt机制实现人工介入
"""

from typing import Dict, Any
from core.state import GraphState


class HumanReviewAgent:
    """
    人工审核Agent
    
    使用LangGraph 1.0+的interrupt机制
    """
    
    def review(self, state: GraphState) -> Dict[str, Any]:
        """
        人工审核（Mock实现：自动确认）
        
        实际实现中会调用interrupt暂停执行等待人工输入
        """
        review_count = state.get("s1_review_count", 0)
        max_reviews = state.get("input_max_iterations", 3)
        
        # Mock阶段：自动确认（超过一定次数后）
        if review_count >= 1:  # 第一次审核后自动确认
            print(f"   [Mock] 自动确认设计规格")
            return {
                "s1_user_decision": "confirm",
                "s1_is_confirmed": True,
                "s1_review_count": review_count + 1
            }
        
        # 模拟人工审核界面
        design_spec = state.get("s1_design_spec", {})
        print(f"\n👤 [S1] Human Review 等待审核...")
        print(f"   页面: {design_spec.get('meta', {}).get('name', '未命名')}")
        print(f"   Section数量: {len(design_spec.get('sections', []))}")
        print(f"   [Mock] 模拟人工确认")
        
        return {
            "s1_user_decision": "confirm",
            "s1_is_confirmed": True,
            "s1_review_count": review_count + 1
        }


def human_review_node(state: GraphState) -> GraphState:
    """
    LangGraph节点：人工审核
    
    注意：实际实现中这里会调用interrupt()暂停执行
    Mock阶段：自动确认
    """
    agent = HumanReviewAgent()
    result = agent.review(state)
    
    # 同时更新桥接层状态
    return {
        **state,
        **result,
        "bridge_design_data": state.get("s1_design_spec"),
        "bridge_design_url": "mock://design/spec"  # Mock阶段无真实URL
    }


def should_continue_after_review(state: GraphState) -> str:
    """
    条件边函数：根据审核结果决定下一步
    
    返回: "system2" | "regenerate" | "end"
    """
    if state.get("s1_is_confirmed"):
        return "system2"
    elif state.get("s1_user_decision") == "regenerate":
        if state.get("s1_review_count", 0) < 3:
            return "regenerate"
    
    return "end"
