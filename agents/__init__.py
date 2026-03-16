"""
Project Hermes - Agents Module

包含所有Agent节点：
- System 1 Agents: 设计稿生成
  - s1_requirement_analyzer: 需求解析
  - s1_design_spec_generator: 设计规格生成
  - s1_human_review: 人工审核

- System 2 Agents: 代码生成
  - s2_code_generator: 代码生成
  - s2_validator: 代码验证（待实现）
  - s2_refinement: 迭代优化（待实现）
"""

from agents.s1_requirement_analyzer import (
    RequirementAnalyzerAgent,
    requirement_analyzer_node,
)
from agents.s1_design_spec_generator import (
    DesignSpecGeneratorAgent,
    design_spec_generator_node,
)
from agents.s1_human_review import (
    HumanReviewAgent,
    human_review_node,
    should_continue_after_review,
)
from agents.s2_code_generator import (
    CodeGeneratorAgent,
    code_generator_node,
)

__all__ = [
    # S1 Agents
    "RequirementAnalyzerAgent",
    "requirement_analyzer_node",
    "DesignSpecGeneratorAgent",
    "design_spec_generator_node",
    "HumanReviewAgent",
    "human_review_node",
    "should_continue_after_review",
    # S2 Agents
    "CodeGeneratorAgent",
    "code_generator_node",
]
