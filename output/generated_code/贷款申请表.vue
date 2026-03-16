<template>
  <div class="贷款申请表-container">
    <el-card class="form-card">
      <template #title>
        <h2>贷款申请表</h2>
      </template>
      
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="120px"
      >
    <h3 class="section-title">个人信息</h3>
        <el-form-item label="姓名" prop="customer_name">
          <el-input v-model="formData.customer_name" placeholder="" />
        </el-form-item>
        <el-form-item label="手机号码" prop="phone">
          <el-input v-model="formData.phone" placeholder="" />
        </el-form-item>
        <el-form-item label="身份证号" prop="id_card">
          <el-input v-model="formData.id_card" placeholder="" />
        </el-form-item>
    <h3 class="section-title">贷款信息</h3>
        <el-form-item label="贷款金额" prop="loan_amount">
          <el-input-number v-model="formData.loan_amount" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>
        <el-form-item label="贷款期限" prop="loan_term">
          <el-select v-model="formData.loan_term" placeholder="" style="width: 100%">
            <el-option label="12期" value="12期" />
            <el-option label="24期" value="24期" />
            <el-option label="36期" value="36期" />
          </el-select>
        </el-form-item>
        
        <el-form-item>
          <div class="action-buttons">
            <el-button type="primary" @click="handleSubmit">提交申请</el-button>
          </div>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'

// 表单数据
const formData = reactive({
  customer_name: '',
  phone: '',
  id_card: '',
  loan_amount: '',
  loan_term: '',
})

// 表单校验规则
const formRules: FormRules = {
  customer_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入手机号码', trigger: 'blur' }],
  id_card: [{ required: true, message: '请输入身份证号', trigger: 'blur' }],
  loan_amount: [{ required: true, message: '请输入贷款金额', trigger: 'blur' }],
  loan_term: [{ required: true, message: '请输入贷款期限', trigger: 'blur' }],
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
@import './贷款申请表.css';
</style>
