<script setup lang="ts">
import { computed } from 'vue'
import type { TradeRecord } from '@/types/tradeRecord'

const props = defineProps<{
  records: TradeRecord[]
  loading?: boolean
}>()

const emit = defineEmits<{
  view: [id: number]
  edit: [id: number]
  delete: [id: number]
}>()

// Format direction for display
const formatDirection = (direction: string) => {
  return direction === 'buy' ? '买入' : '卖出'
}

// Direction tag type
const directionType = (direction: string) => {
  return direction === 'buy' ? 'success' : 'danger'
}

// Format price
const formatPrice = (price: number) => {
  return price.toFixed(2)
}

// Calculate total amount
const totalAmount = (record: TradeRecord) => {
  return (record.price * record.quantity).toFixed(2)
}

// Empty state
const isEmpty = computed(() => props.records.length === 0)
</script>

<template>
  <div class="trade-record-list">
    <el-table :data="records" v-loading="loading" stripe style="width: 100%">
      <el-table-column prop="trade_date" label="交易日期" width="120" />
      <el-table-column prop="trade_time" label="交易时间" width="100" />
      <el-table-column prop="direction" label="方向" width="80">
        <template #default="{ row }">
          <el-tag :type="directionType(row.direction)" size="small">
            {{ formatDirection(row.direction) }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="stock_code" label="股票代码" width="100" />
      <el-table-column prop="stock_name" label="股票名称" min-width="120" show-overflow-tooltip />
      <el-table-column prop="price" label="成交价格" width="100">
        <template #default="{ row }">
          {{ formatPrice(row.price) }}
        </template>
      </el-table-column>
      <el-table-column prop="quantity" label="成交数量" width="100" />
      <el-table-column label="成交金额" width="110">
        <template #default="{ row }">
          {{ totalAmount(row) }}
        </template>
      </el-table-column>
      <el-table-column label="操作" width="180" fixed="right">
        <template #default="{ row }">
          <el-button type="primary" link size="small" @click="emit('view', row.id)">
            详情
          </el-button>
          <el-button type="primary" link size="small" @click="emit('edit', row.id)">
            编辑
          </el-button>
          <el-button type="danger" link size="small" @click="emit('delete', row.id)">
            删除
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-empty v-if="isEmpty && !loading" description="暂无交易记录" />
  </div>
</template>

<style scoped>
.trade-record-list {
  width: 100%;
}
</style>