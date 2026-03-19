/**
 * Validation utility functions
 */

/**
 * Validate stock code
 * @param value Stock code string
 * @returns true if valid, error message if invalid
 */
export function validateStockCode(value: string): boolean | string {
  if (!value || value.trim() === '') {
    return '请填写股票代码'
  }
  if (value.length > 20) {
    return '股票代码不能超过20个字符'
  }
  return true
}

/**
 * Validate stock name
 * @param value Stock name string
 * @returns true if valid, error message if invalid
 */
export function validateStockName(value: string): boolean | string {
  if (!value || value.trim() === '') {
    return '请填写股票名称'
  }
  if (value.length > 50) {
    return '股票名称不能超过50个字符'
  }
  return true
}

/**
 * Validate price
 * @param value Price number
 * @returns true if valid, error message if invalid
 */
export function validatePrice(value: number | string): boolean | string {
  const num = Number(value)
  if (isNaN(num)) {
    return '请输入有效的成交价格'
  }
  if (num <= 0) {
    return '请输入大于0的数值'
  }
  return true
}

/**
 * Validate quantity
 * @param value Quantity number
 * @returns true if valid, error message if invalid
 */
export function validateQuantity(value: number | string): boolean | string {
  const num = Number(value)
  if (isNaN(num) || !Number.isInteger(num)) {
    return '请输入有效的整数'
  }
  if (num <= 0) {
    return '请输入大于0的整数'
  }
  return true
}

/**
 * Validate optional fee field
 * @param value Fee amount
 * @param fieldName Field name for error message
 * @returns true if valid, error message if invalid
 */
export function validateOptionalFee(
  value: number | string | undefined,
  fieldName: string
): boolean | string {
  if (value === undefined || value === '' || value === null) {
    return true
  }
  const num = Number(value)
  if (isNaN(num)) {
    return `请输入有效的${fieldName}金额`
  }
  if (num < 0) {
    return `${fieldName}不能为负数`
  }
  return true
}

/**
 * Validate remark length
 * @param value Remark string
 * @returns true if valid, error message if invalid
 */
export function validateRemark(value: string): boolean | string {
  if (!value) {
    return true
  }
  if (value.length > 200) {
    return '备注不能超过200个字符'
  }
  return true
}

/**
 * Validate date range
 * @param startDate Start date
 * @param endDate End date
 * @returns true if valid, error message if invalid
 */
export function validateDateRange(startDate: string, endDate: string): boolean | string {
  if (!startDate || !endDate) {
    return true
  }
  if (new Date(startDate) > new Date(endDate)) {
    return '起始日期不能晚于结束日期'
  }
  return true
}