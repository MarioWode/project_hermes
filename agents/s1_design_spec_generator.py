"""
System 1: Design Spec Generator Agent (Mock版本)

职责：将需求分析转换为设计规格
Mock阶段：返回增强版的规格文档
"""

from typing import Dict, Any
from core.state import GraphState


class DesignSpecGeneratorAgent:
    """
    设计规格生成Agent
    
    Mock实现：基于需求分析结果生成完整的设计规格
    """
    
    def generate(self, requirement_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成设计规格
        
        实际实现中会调用LLM，Mock阶段基于模板填充
        """
        page_name = requirement_analysis.get("page_name", "未命名页面")
        page_type = requirement_analysis.get("page_type", "form")
        sections = requirement_analysis.get("sections", [])
        
        # 构建设计规格
        design_spec = {
            "meta": {
                "name": page_name,
                "type": page_type,
                "version": "1.0",
                "description": requirement_analysis.get("description", "")
            },
            "layout": {
                "type": "vertical_stack",
                "padding": "24px",
                "gap": "16px",
                "max_width": "800px",
                "centered": True
            },
            "design_tokens": {
                "primary_color": "#1890ff",
                "secondary_color": "#f0f0f0",
                "text_primary": "#262626",
                "text_secondary": "#8c8c8c",
                "border_radius": "8px",
                "font_family": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto"
            },
            "sections": [],
            "actions": requirement_analysis.get("actions", [])
        }
        
        # 处理每个section
        for section in sections:
            spec_section = {
                "title": section.get("title", ""),
                "type": "form_section",
                "layout": {
                    "type": "vertical",
                    "gap": "12px"
                },
                "style": {
                    "background": "#ffffff",
                    "padding": "20px",
                    "border_radius": "8px",
                    "border": "1px solid #e8e8e8"
                },
                "fields": []
            }
            
            for field in section.get("fields", []):
                spec_field = {
                    "name": field.get("name"),
                    "label": field.get("label"),
                    "type": self._map_field_type(field.get("type")),
                    "required": field.get("required", False),
                    "validation": field.get("validation") if field.get("required") else None,
                    "placeholder": field.get("placeholder", ""),
                    "options": field.get("options") if field.get("type") in ["select", "radio", "checkbox"] else None,
                    "style": {
                        "width": "100%",
                        "height": "auto" if field.get("type") != "textarea" else "80px"
                    }
                }
                spec_section["fields"].append(spec_field)
            
            design_spec["sections"].append(spec_section)
        
        return design_spec
    
    def _map_field_type(self, field_type: str) -> str:
        """映射字段类型到UI组件类型"""
        type_mapping = {
            "text": "Input",
            "tel": "Input",
            "number": "InputNumber",
            "select": "Select",
            "radio": "RadioGroup",
            "checkbox": "Checkbox",
            "textarea": "TextArea",
            "date": "DatePicker",
            "switch": "Switch",
            "slider": "Slider"
        }
        return type_mapping.get(field_type, "Input")


# LangGraph节点函数
def design_spec_generator_node(state: GraphState) -> GraphState:
    """
    LangGraph节点：设计规格生成
    
    输入：state["s1_requirement_analysis"]
    输出：state["s1_design_spec"]
    """
    print(f"\n🎨 [S1] Design Spec Generator 开始生成...")
    
    if not state.get("s1_requirement_analysis"):
        return {
            **state,
            "status": "failed",
            "error_message": "需求分析结果为空"
        }
    
    agent = DesignSpecGeneratorAgent()
    design_spec = agent.generate(state["s1_requirement_analysis"])
    
    print(f"   输出: 设计规格 '{design_spec['meta']['name']}'")
    print(f"   Section数量: {len(design_spec['sections'])}")
    
    return {
        **state,
        "s1_design_spec": design_spec
    }
