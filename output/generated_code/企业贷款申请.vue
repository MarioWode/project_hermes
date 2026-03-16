<template>
  <div class="企业贷款申请-container">
    <card class="form-card">
      <template #title>
        <h2>企业贷款申请</h2>
      </template>
      
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="120px"
      >
    <h3 class="section-title">企业信息</h3>
        <el-form-item label="企业名称" prop="company_name">
          <el-input v-model="formData.company_name" placeholder="" />
        </el-form-item>
        <el-form-item label="营业执照号" prop="business_license">
          <el-input v-model="formData.business_license" placeholder="" />
        </el-form-item>
        
        <el-form-item>
          <div class="action-buttons">
            <el-button type="primary" @click="handleSubmit">提交</el-button>
          </div>
        </el-form-item>
      </el-form>
    </card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'

// 表单数据
const formData = reactive({
  company_name: '',
  business_license: '',
})

// 表单校验规则
const formRules: FormRules = {
  company_name: [{ required: true, message: '请输入企业名称', trigger: 'blur' }],
  business_license: [{ required: true, message: '请输入营业执照号', trigger: 'blur' }],
}

const formRef = ref<FormInstance>()

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate((valid, fields) => {
    if (valid) {
      ElMessage.success('提交成功')
      console.log('Form data:', formData)
    } else {
      ElMessage.error('请检查表单填写是否正确')
      console.error('Validation failed:', fields)
    }
  })
}

// 重置表单
const handleReset = () => {
  if (!formRef.value) return
  formRef.value.resetFields()
}
</script>

<style scoped>
@import './企业贷款申请.css';
</style>
