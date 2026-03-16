"""
LangGraph图定义 - 端到端流程编排

流程：
START -> S1:需求解析 -> S1:设计规格 -> S1:人工审核 -> 
        桥接层 -> S2:代码生成 -> END
"""

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from typing import Literal

from core.state import GraphState, create_initial_state
from agents.s1_requirement_analyzer import requirement_analyzer_node
from agents.s1_design_spec_generator import design_spec_generator_node
from agents.s1_human_review import human_review_node, should_continue_after_review
from agents.s2_code_generator import code_generator_node


def build_ui_generation_graph():
    """
    构建UI生成LangGraph
    
    LangGraph 1.0+ 语法：
    - 使用 START/END 常量
    - 使用 add_conditional_edges 添加条件边
    - 使用 checkpointer 支持状态持久化
    """
    workflow = StateGraph(GraphState)
    
    # ==================== 添加节点 ====================
    # System 1: 设计稿生成
    workflow.add_node("s1_requirement_analyzer", requirement_analyzer_node)
    workflow.add_node("s1_design_spec_generator", design_spec_generator_node)
    workflow.add_node("s1_human_review", human_review_node)
    
    # System 2: 代码生成
    workflow.add_node("s2_code_generator", code_generator_node)
    
    # ==================== 添加边 ====================
    # 主线流程
    workflow.add_edge(START, "s1_requirement_analyzer")
    workflow.add_edge("s1_requirement_analyzer", "s1_design_spec_generator")
    workflow.add_edge("s1_design_spec_generator", "s1_human_review")
    
    # 人工审核后的条件分支
    workflow.add_conditional_edges(
        "s1_human_review",
        should_continue_after_review,
        {
            "system2": "s2_code_generator",
            "regenerate": "s1_design_spec_generator",  # 重新生成设计规格
            "end": END
        }
    )
    
    # 代码生成后结束
    workflow.add_edge("s2_code_generator", END)
    
    # ==================== 编译图 ====================
    # 使用InMemorySaver作为checkpoint（开发环境）
    # 生产环境建议：SqliteSaver, PostgresSaver, RedisSaver
    checkpointer = InMemorySaver()
    
    return workflow.compile(checkpointer=checkpointer)


# 便捷函数
async def run_pipeline(requirement: str, thread_id: str = None) -> GraphState:
    """
    运行完整流程
    
    示例：
        result = await run_pipeline("创建一个贷款申请表")
    """
    import uuid
    
    if thread_id is None:
        thread_id = str(uuid.uuid4())
    
    graph = build_ui_generation_graph()
    initial_state = create_initial_state(requirement)
    
    config = {"configurable": {"thread_id": thread_id}}
    
    # 执行图
    result = await graph.ainvoke(initial_state, config=config)
    
    return result
