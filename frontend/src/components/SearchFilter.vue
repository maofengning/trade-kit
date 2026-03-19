<script setup lang="ts">
import type { TradeDirection } from '@/types/tradeRecord'

const props = defineProps<{
  direction?: TradeDirection
  stockCode?: string
  stockName?: string
  startDate?: string
  endDate?: string
}>()

const emit = defineEmits<{
  'update:direction': [value: TradeDirection | undefined]
  'update:stockCode': [value: string]
  'update:stockName': [value: string]
  'update:startDate': [value: string]
  'update:endDate': [value: string]
  search: []
  reset: []
}>()

// Direction options
const directionOptions = [
  { label: '全部', value: '' },
  { label: '买入', value: 'buy' },
  { label: '卖出', value: 'sell' },
]

// Handle direction change
const handleDirectionChange = (value: string) => {
  emit('update:direction', value as TradeDirection | undefined || undefined)
}

// Handle search
const handleSearch = () => {
  emit('search')
}

// Handle reset
const handleReset = () => {
  emit('reset')
}
</script>

<template>
  <div class="search-filter">
    <el-form inline>
      <el-form-item label="交易方向">
        <el-select
          :model-value="direction"
          placeholder="全部"
          clearable
          style="width: 120px"
          @update:model-value="handleDirectionChange"
        >
          <el-option
            v-for="option in directionOptions"
            :key="option.value"
            :label="option.label"
            :value="option.value"
          />
        </el-select>
      </el-form-item>

      <el-form-item label="股票代码">
        <el-input
          :model-value="stockCode"
          placeholder="支持模糊查询"
          clearable
          style="width: 150px"
          @update:model-value="emit('update:stockCode', $event)"
        />
      </el-form-item>

      <el-form-item label="股票名称">
        <el-input
          :model-value="stockName"
          placeholder="支持模糊查询"
          clearable
          style="width: 150px"
          @update:model-value="emit('update:stockName', $event)"
        />
      </el-form-item>

      <el-form-item label="日期范围">
        <el-date-picker
          :model-value="startDate"
          type="date"
          placeholder="开始日期"
          value-format="YYYY-MM-DD"
          style="width: 140px"
          @update:model-value="emit('update:startDate', $event)"
        />
        <span style="margin: 0 8px">至</span>
        <el-date-picker
          :model-value="endDate"
          type="date"
          placeholder="结束日期"
          value-format="YYYY-MM-DD"
          style="width: 140px"
          @update:model-value="emit('update:endDate', $event)"
        />
      </el-form-item>

      <el-form-item>
        <el-button type="primary" @click="handleSearch">
          <el-icon><Search /></el-icon>
          查询
        </el-button>
        <el-button @click="handleReset">
          <el-icon><Refresh /></el-icon>
          重置
        </el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<style scoped>
.search-filter {
  margin-bottom: 20px;
  padding: 16px;
  background-color: #fff;
  border-radius: 4px;
}
</style>