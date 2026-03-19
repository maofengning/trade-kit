<script setup lang="ts">
import { onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useTradeRecordsStore } from '@/stores/tradeRecords'

const router = useRouter()
const route = useRoute()
const store = useTradeRecordsStore()

// Record ID from route
const recordId = computed(() => Number(route.params.id))

// Load record on mount
onMounted(async () => {
  try {
    await store.fetchRecord(recordId.value)
  } catch {
    ElMessage.error('获取交易记录详情失败')
    router.push('/')
  }
})

// Format direction
const formatDirection = (direction: string) => {
  return direction === 'buy' ? '买入' : '卖出'
}

// Direction tag type
const directionType = (direction: string) => {
  return direction === 'buy' ? 'success' : 'danger'
}

// Calculate total amount
const totalAmount = computed(() => {
  if (!store.currentRecord) return '0.00'
  return (store.currentRecord.price * store.currentRecord.quantity).toFixed(2)
})

// Handle edit
function handleEdit() {
  router.push(`/edit/${recordId.value}`)
}

// Handle back
function handleBack() {
  router.push('/')
}
</script>

<template>
  <div class="detail-view" v-if="store.currentRecord">
    <div class="page-header">
      <h2>交易记录详情</h2>
      <div class="actions">
        <el-button type="primary" @click="handleEdit">编辑</el-button>
        <el-button @click="handleBack">返回</el-button>
      </div>
    </div>

    <el-card>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="交易日期">
          {{ store.currentRecord.trade_date }}
        </el-descriptions-item>
        <el-descriptions-item label="交易时间">
          {{ store.currentRecord.trade_time }}
        </el-descriptions-item>
        <el-descriptions-item label="交易方向">
          <el-tag :type="directionType(store.currentRecord.direction)" size="small">
            {{ formatDirection(store.currentRecord.direction) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="股票代码">
          {{ store.currentRecord.stock_code }}
        </el-descriptions-item>
        <el-descriptions-item label="股票名称">
          {{ store.currentRecord.stock_name }}
        </el-descriptions-item>
        <el-descriptions-item label="成交价格">
          {{ store.currentRecord.price.toFixed(2) }} 元
        </el-descriptions-item>
        <el-descriptions-item label="成交数量">
          {{ store.currentRecord.quantity }} 股
        </el-descriptions-item>
        <el-descriptions-item label="成交金额">
          {{ totalAmount }} 元
        </el-descriptions-item>
      </el-descriptions>

      <el-divider content-position="left">费用信息</el-divider>

      <el-descriptions :column="3" border>
        <el-descriptions-item label="交易佣金">
          {{ store.currentRecord.commission?.toFixed(2) || '-' }} 元
        </el-descriptions-item>
        <el-descriptions-item label="印花税">
          {{ store.currentRecord.stamp_tax?.toFixed(2) || '-' }} 元
        </el-descriptions-item>
        <el-descriptions-item label="过户费">
          {{ store.currentRecord.transfer_fee?.toFixed(2) || '-' }} 元
        </el-descriptions-item>
      </el-descriptions>

      <el-divider content-position="left">其他信息</el-divider>

      <el-descriptions :column="1" border>
        <el-descriptions-item label="备注">
          {{ store.currentRecord.remark || '无' }}
        </el-descriptions-item>
        <el-descriptions-item label="创建时间">
          {{ store.currentRecord.created_at }}
        </el-descriptions-item>
        <el-descriptions-item label="更新时间">
          {{ store.currentRecord.updated_at }}
        </el-descriptions-item>
      </el-descriptions>
    </el-card>
  </div>

  <div v-else class="loading-container">
    <el-skeleton :rows="10" animated />
  </div>
</template>

<style scoped>
.detail-view {
  background-color: #fff;
  padding: 20px;
  border-radius: 4px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.page-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 500;
}

.actions {
  display: flex;
  gap: 10px;
}

.loading-container {
  padding: 20px;
}
</style>