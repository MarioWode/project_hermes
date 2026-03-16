"""
GraphState定义 - 使用TypedDict确保类型安全
修复：所有字段初始化为Optional，防止未定义问题
"""

from typing import TypedDict, Optional, Any, Dict, List
try:
    from typing import Annotated
except ImportError:
    from typing_extensions import Annotated
import operator


class GraphState(TypedDict):
    """
    LangGraph全局状态定义
    
    字段命名规范：
    - 输入项：input_*
    - 中间结果：*_result
    - 输出项：output_*
    - 控制项：iteration_count, status等
    """
    
    # ==================== 输入项 ====================
    input_requirement: str  # 用户原始需求描述
    input_target_score: float  # 目标完成度（默认0.9）
    input_max_iterations: int  # 最大迭代次数（默认5）
    
    # ==================== System 1状态 ====================
    # 需求解析
    s1_requirement_analysis: Optional[Dict[str, Any]]  # 结构化需求分析
    
    # 设计规格
    s1_design_spec: Optional[Dict[str, Any]]  # 设计规格文档
    
    # 人工审核
    s1_review_count: int  # 审核次数
    s1_user_decision: Optional[str]  # "confirm", "regenerate", "edit"
    s1_is_confirmed: bool  # 是否已确认
    
    # ==================== 桥接层状态 ====================
    bridge_design_url: Optional[str]  # 设计稿URL（Mock阶段为None）
    bridge_design_data: Optional[Dict[str, Any]]  # 设计数据
    
    # ==================== System 2状态 ====================
    # 代码生成
    s2_component_specs: Optional[List[Dict[str, Any]]]  # 组件规格列表
    s2_generated_code: Optional[Dict[str, str]]  # 生成的代码文件
    s2_optimized_code: Optional[Dict[str, str]]  # 优化后的代码
    
    # 验证（Mock阶段跳过）
    s2_validation_result: Optional[Dict[str, Any]]  # 验证结果
    s2_quality_score: Optional[float]  # 质量评分
    s2_feedback: Optional[Dict[str, Any]]  # 反馈信息
    
    # ==================== 控制项 ====================
    iteration_count: int  # 当前迭代次数
    status: str  # "running", "completed", "failed", "max_iterations_reached"
    error_message: Optional[str]  # 错误信息
    
    # ==================== 输出项 ====================
    output_final_code: Optional[Dict[str, str]]  # 最终代码
    output_report: Optional[Dict[str, Any]]  # 执行报告


def create_initial_state(requirement: str) -> GraphState:
    """创建初始状态"""
    return {
        # 输入
        "input_requirement": requirement,
        "input_target_score": 0.9,
        "input_max_iterations": 5,
        
        # System 1
        "s1_requirement_analysis": None,
        "s1_design_spec": None,
        "s1_review_count": 0,
        "s1_user_decision": None,
        "s1_is_confirmed": False,
        
        # 桥接层
        "bridge_design_url": None,
        "bridge_design_data": None,
        
        # System 2
        "s2_component_specs": None,
        "s2_generated_code": None,
        "s2_optimized_code": None,
        "s2_validation_result": None,
        "s2_quality_score": None,
        "s2_feedback": None,
        
        # 控制
        "iteration_count": 0,
        "status": "running",
        "error_message": None,
        
        # 输出
        "output_final_code": None,
        "output_report": None
    }
