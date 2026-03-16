"""
System 2: Code Generator Agent (Mock版本)

职责：从设计规格生成前端代码
Mock阶段：使用模板引擎生成固定格式的Vue代码
"""

from typing import Dict, Any, List
from core.state import GraphState


class CodeGeneratorAgent:
    """
    代码生成Agent
    
    Mock实现：基于模板生成Vue3 + Element Plus代码
    """
    
    def generate(self, design_spec: Dict[str, Any]) -> Dict[str, str]:
        """
        生成代码
        
        返回: {"file_name": "file_content", ...}
        """
        page_name = design_spec.get("meta", {}).get("name", "UnnamedPage")
        component_name = self._to_pascal_case(page_name)
        
        # 生成Vue单文件组件
        vue_code = self._generate_vue_component(component_name, design_spec)
        
        # 生成样式文件
        css_code = self._generate_styles(component_name, design_spec)
        
        # 生成类型定义
        types_code = self._generate_types(component_name, design_spec)
        
        return {
            f"{component_name}.vue": vue_code,
            f"{component_name}.css": css_code,
            f"{component_name}.types.ts": types_code
        }
    
    def _generate_vue_component(self, component_name: str, design_spec: Dict[str, Any]) -> str:
        """生成Vue组件代码"""
        
        sections = design_spec.get("sections", [])
        form_items = []
        
        for section in sections:
            section_title = section.get("title", "")
            if section_title:
                form_items.append(f"    <h3 class=\"section-title\">{section_title}</h3>")
            
            for field in section.get("fields", []):
                field_code = self._generate_field_code(field)
                form_items.append(field_code)
        
        actions = design_spec.get("actions", [])
        action_buttons = self._generate_action_buttons(actions)
        
        template = f"""<template>
  <div class="{component_name.lower()}-container">
    <el-card class="form-card">
      <template #title>
        <h2>{design_spec.get("meta", {}).get("name", "")}</h2>
      </template>
      
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="120px"
      >
{chr(10).join(form_items)}
        
        <el-form-item>
          <div class="action-buttons">
{action_buttons}
          </div>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import {{ ref, reactive }} from 'vue'
import {{ ElMessage }} from 'element-plus'
import type {{ FormInstance, FormRules }} from 'element-plus'

// 表单数据
const formData = reactive({{
{self._generate_form_data(sections)}
}})

// 表单校验规则
const formRules: FormRules = {{
{self._generate_form_rules(sections)}
}}

const formRef = ref<FormInstance>()

// 提交表单
const handleSubmit = async () => {{
  if (!formRef.value) return
  
  await formRef.value.validate((valid, fields) => {{
    if (valid) {{
      ElMessage.success('提交成功')
      console.log('Form data:', formData)
    }} else {{
      ElMessage.error('请检查表单填写是否正确')
      console.error('Validation failed:', fields)
    }}
  }})
}}

// 重置表单
const handleReset = () => {{
  if (!formRef.value) return
  formRef.value.resetFields()
}}
</script>

<style scoped>
@import './{component_name}.css';
</style>
"""
        return template
    
    def _generate_field_code(self, field: Dict[str, Any]) -> str:
        """生成单个字段的代码（增强版）"""
        field_type = field.get("type", "Input")
        field_name = field.get("name", "")
        field_label = field.get("label", "")
        placeholder = field.get("placeholder", f"请输入{field_label}")
        options = field.get("options", [])
        
        prop_line = f'prop="{field_name}"'
        
        # 根据字段类型生成对应组件
        if field_type == "InputNumber":
            return f'''        <el-form-item label="{field_label}" {prop_line}>
          <el-input-number v-model="formData.{field_name}" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>'''
        
        elif field_type == "Select" and options:
            options_html = "\n            ".join([
                f'<el-option label="{opt}" value="{opt}" />' 
                for opt in options[:6]
            ])
            return f'''        <el-form-item label="{field_label}" {prop_line}>
          <el-select v-model="formData.{field_name}" placeholder="{placeholder}" style="width: 100%">
            {options_html}
          </el-select>
        </el-form-item>'''
        
        elif field_type == "RadioGroup" and options:
            radios = "\n            ".join([
                f'<el-radio label="{opt}">{opt}</el-radio>' 
                for opt in options[:4]
            ])
            return f'''        <el-form-item label="{field_label}" {prop_line}>
          <el-radio-group v-model="formData.{field_name}">
            {radios}
          </el-radio-group>
        </el-form-item>'''
        
        elif field_type == "TextArea":
            return f'''        <el-form-item label="{field_label}" {prop_line}>
          <el-input v-model="formData.{field_name}" type="textarea" rows="3" placeholder="{placeholder}" />
        </el-form-item>'''
        
        else:  # 默认Input
            return f'''        <el-form-item label="{field_label}" {prop_line}>
          <el-input v-model="formData.{field_name}" placeholder="{placeholder}" />
        </el-form-item>'''
    
    def _generate_action_buttons(self, actions: List[Dict[str, Any]]) -> str:
        """生成操作按钮代码"""
        buttons = []
        for action in actions:
            action_type = action.get("type", "")
            label = action.get("label", "")
            primary = action.get("primary", False)
            
            if action_type == "submit":
                btn_type = "primary" if primary else "default"
                buttons.append(f'            <el-button type="{btn_type}" @click="handleSubmit">{label}</el-button>')
            elif action_type == "reset":
                buttons.append(f'            <el-button @click="handleReset">{label}</el-button>')
            else:
                buttons.append(f'            <el-button>{label}</el-button>')
        
        return "\n".join(buttons) if buttons else '            <el-button type="primary" @click="handleSubmit">提交</el-button>'
    
    def _generate_form_data(self, sections: List[Dict[str, Any]]) -> str:
        """生成表单数据初始化代码"""
        fields = []
        for section in sections:
            for field in section.get("fields", []):
                field_name = field.get("name", "")
                if field_name:
                    fields.append(f"  {field_name}: '',")
        return "\n".join(fields) if fields else "  // 表单字段"
    
    def _generate_form_rules(self, sections: List[Dict[str, Any]]) -> str:
        """生成表单校验规则代码"""
        rules = []
        for section in sections:
            for field in section.get("fields", []):
                if field.get("required"):
                    field_name = field.get("name", "")
                    field_label = field.get("label", "")
                    if field_name:
                        rules.append(f"  {field_name}: [{{ required: true, message: '请输入{field_label}', trigger: 'blur' }}],")
        
        return "\n".join(rules) if rules else "  // 校验规则"
    
    def _generate_styles(self, component_name: str, design_spec: Dict[str, Any]) -> str:
        """生成CSS样式"""
        return f"""/* {component_name} 样式 */
.{component_name.lower()}-container {{
  max-width: 800px;
  margin: 0 auto;
  padding: 24px;
}}

.form-card {{
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}}

.section-title {{
  font-size: 16px;
  font-weight: 600;
  color: #262626;
  margin: 24px 0 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid #e8e8e8;
}}

.section-title:first-child {{
  margin-top: 0;
}}

.action-buttons {{
  display: flex;
  gap: 12px;
  justify-content: center;
  margin-top: 24px;
}}
"""
    
    def _generate_types(self, component_name: str, design_spec: Dict[str, Any]) -> str:
        """生成TypeScript类型定义"""
        return f"""// {component_name} 类型定义

export interface {component_name}FormData {{
{self._generate_type_fields(design_spec.get("sections", []))}
}}

export interface {component_name}Props {{
  title?: string
  onSubmit?: (data: {component_name}FormData) => void
  onReset?: () => void
}}
"""
    
    def _generate_type_fields(self, sections: List[Dict[str, Any]]) -> str:
        """生成类型字段"""
        fields = []
        for section in sections:
            for field in section.get("fields", []):
                field_name = field.get("name", "")
                field_type = "string"  # Mock简化
                if field_name:
                    optional = "" if field.get("required") else "?"
                    fields.append(f"  {field_name}{optional}: {field_type}")
        return "\n".join(fields) if fields else "  // 字段定义"
    
    def _to_pascal_case(self, text: str) -> str:
        """转换为PascalCase"""
        return ''.join(word.capitalize() for word in text.replace('-', ' ').replace('_', ' ').split())


# LangGraph节点函数
def code_generator_node(state: GraphState) -> GraphState:
    """
    LangGraph节点：代码生成
    
    输入：state["bridge_design_data"]
    输出：state["s2_generated_code"]
    """
    print(f"\n💻 [S2] Code Generator 开始生成代码...")
    
    design_spec = state.get("bridge_design_data")
    if not design_spec:
        return {
            **state,
            "status": "failed",
            "error_message": "设计规格为空"
        }
    
    agent = CodeGeneratorAgent()
    generated_code = agent.generate(design_spec)
    
    print(f"   输出: {len(generated_code)} 个文件")
    for filename in generated_code.keys():
        print(f"   - {filename}")
    
    return {
        **state,
        "s2_generated_code": generated_code,
        "output_final_code": generated_code,
        "status": "completed"
    }
