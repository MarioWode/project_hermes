// 企业贷款申请 类型定义

export interface 企业贷款申请FormData {
  company_name: string
  business_license: string
}

export interface 企业贷款申请Props {
  title?: string
  onSubmit?: (data: 企业贷款申请FormData) => void
  onReset?: () => void
}
