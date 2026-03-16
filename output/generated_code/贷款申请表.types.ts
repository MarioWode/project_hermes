// 贷款申请表 类型定义

export interface 贷款申请表FormData {
  customer_name: string
  phone: string
  id_card: string
  loan_amount: string
  loan_term: string
}

export interface 贷款申请表Props {
  title?: string
  onSubmit?: (data: 贷款申请表FormData) => void
  onReset?: () => void
}
