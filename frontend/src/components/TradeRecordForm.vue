<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import type { TradeRecord, TradeRecordCreate, TradeDirection } from '@/types/tradeRecord'
import {
  validateStockCode,
  validateStockName,
  validatePrice,
  validateQuantity,
  validateOptionalFee,
  validateRemark,
} from '@/utils/validators'

const props = defineProps<{
  modelValue?: TradeRecord | null
  isEdit?: boolean
}>()

const emit = defineEmits<{
  submit: [data: TradeRecordCreate]
  cancel: []
}>()

// Form data
const formRef = ref<FormInstance>()
const formData = ref<TradeRecordCreate>({
  trade_date: '',
  trade_time: '',
  direction: 'buy',
  stock_code: '',
  stock_name: '',
  price: 0,
  quantity: 0,
  commission: undefined,
  stamp_tax: undefined,
  transfer_fee: undefined,
  remark: '',
})

// Set default date and time
const today = new Date().toISOString().split('T')[0]
const now = new Date().toTimeString().split(' ')[0]

// Initialize form with model value for editing
watch(
  () => props.modelValue,
  (val) => {
    if (val) {
      formData.value = {
        trade_date: val.trade_date,
        trade_time: val.trade_time,
        direction: val.direction,
        stock_code: val.stock_code,
        stock_name: val.stock_name,
        price: val.price,
        quantity: val.quantity,
        commission: val.commission,
        stamp_tax: val.stamp_tax,
        transfer_fee: val.transfer_fee,
        remark: val.remark || '',
      }
    } else {
      formData.value = {
        trade_date: today,
        trade_time: now,
        direction: 'buy',
        stock_code: '',
        stock_name: '',
        price: 0,
        quantity: 0,
        commission: undefined,
        stamp_tax: undefined,
        transfer_fee: undefined,
        remark: '',
      }
    }
  },
  { immediate: true }
)

// Validation rules
const rules: FormRules = {
  trade_date: [{ required: true, message: '请选择交易日期', trigger: 'change' }],
  trade_time: [{ required: true, message: '请选择交易时间', trigger: 'change' }],
  direction: [{ required: true, message: '请选择交易方向', trigger: 'change' }],
  stock_code: [{ validator: (_, v) => validateStockCode(v), trigger: 'blur' }],
  stock_name: [{ validator: (_, v) => validateStockName(v), trigger: 'blur' }],
  price: [{ validator: (_, v) => validatePrice(v), trigger: 'blur' }],
  quantity: [{ validator: (_, v) => validateQuantity(v), trigger: 'blur' }],
  commission: [{ validator: (_, v) => validateOptionalFee(v, '佣金'), trigger: 'blur' }],
  stamp_tax: [{ validator: (_, v) => validateOptionalFee(v, '印花税'), trigger: 'blur' }],
  transfer_fee: [{ validator: (_, v) => validateOptionalFee(v, '过户费'), trigger: 'blur' }],
  remark: [{ validator: (_, v) => validateRemark(v), trigger: 'blur' }],
}

// Direction options
const directionOptions = [
  { label: '买入', value: 'buy' },
  { label: '卖出', value: 'sell' },
]

// Submit handler
const handleSubmit = async () => {
  if (!formRef.value) return

  try {
    await formRef.value.validate()
    emit('submit', formData.value)
  } catch {
    ElMessage.warning('请检查表单填写是否正确')
  }
}

// Cancel handler
const handleCancel = () => {
  emit('cancel')
}
</script>

<template>
  <el-form ref="formRef" :model="formData" :rules="rules" label-width="100px" class="trade-form">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-form-item label="交易日期" prop="trade_date">
          <el-date-picker
            v-model="formData.trade_date"
            type="date"
            placeholder="选择交易日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
      <el-col :span="12">
        <el-form-item label="交易时间" prop="trade_time">
          <el-time-picker
            v-model="formData.trade_time"
            placeholder="选择交易时间"
            value-format="HH:mm:ss"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
    </el-row>

    <el-form-item label="交易方向" prop="direction">
      <el-radio-group v-model="formData.direction">
        <el-radio
          v-for="option in directionOptions"
          :key="option.value"
          :value="option.value"
        >
          {{ option.label }}
        </el-radio>
      </el-radio-group>
    </el-form-item>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-form-item label="股票代码" prop="stock_code">
          <el-input v-model="formData.stock_code" placeholder="如: 600036" maxlength="20" />
        </el-form-item>
      </el-col>
      <el-col :span="12">
        <el-form-item label="股票名称" prop="stock_name">
          <el-input v-model="formData.stock_name" placeholder="如: 招商银行" maxlength="50" />
        </el-form-item>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-form-item label="成交价格" prop="price">
          <el-input-number
            v-model="formData.price"
            :precision="2"
            :min="0.01"
            :step="0.1"
            placeholder="成交价格"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
      <el-col :span="12">
        <el-form-item label="成交数量" prop="quantity">
          <el-input-number
            v-model="formData.quantity"
            :min="1"
            :step="100"
            placeholder="成交数量"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
    </el-row>

    <el-divider content-position="left">可选信息</el-divider>

    <el-row :gutter="20">
      <el-col :span="8">
        <el-form-item label="交易佣金" prop="commission">
          <el-input-number
            v-model="formData.commission"
            :precision="2"
            :min="0"
            placeholder="佣金"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
      <el-col :span="8">
        <el-form-item label="印花税" prop="stamp_tax">
          <el-input-number
            v-model="formData.stamp_tax"
            :precision="2"
            :min="0"
            placeholder="印花税"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
      <el-col :span="8">
        <el-form-item label="过户费" prop="transfer_fee">
          <el-input-number
            v-model="formData.transfer_fee"
            :precision="2"
            :min="0"
            placeholder="过户费"
            style="width: 100%"
          />
        </el-form-item>
      </el-col>
    </el-row>

    <el-form-item label="备注" prop="remark">
      <el-input
        v-model="formData.remark"
        type="textarea"
        :rows="2"
        placeholder="如: 长期持有、短线套利等"
        maxlength="200"
        show-word-limit
      />
    </el-form-item>

    <el-form-item>
      <el-button type="primary" @click="handleSubmit">
        {{ isEdit ? '保存修改' : '保存' }}
      </el-button>
      <el-button @click="handleCancel">
        {{ isEdit ? '取消修改' : '取消' }}
      </el-button>
    </el-form-item>
  </el-form>
</template>

<style scoped>
.trade-form {
  max-width: 800px;
}
</style>