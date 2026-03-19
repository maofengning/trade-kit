<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import TradeRecordForm from '@/components/TradeRecordForm.vue'
import { useTradeRecordsStore } from '@/stores/tradeRecords'

const router = useRouter()
const store = useTradeRecordsStore()

// Handle form submit
async function handleSubmit(data: any) {
  try {
    await store.createRecord(data)
    ElMessage.success('记录保存成功')
    router.push('/')
  } catch {
    ElMessage.error(store.error || '保存失败，请重试')
  }
}

// Handle cancel
function handleCancel() {
  router.push('/')
}
</script>

<template>
  <div class="create-view">
    <div class="page-header">
      <h2>新增交易记录</h2>
    </div>

    <el-card>
      <TradeRecordForm @submit="handleSubmit" @cancel="handleCancel" />
    </el-card>
  </div>
</template>

<style scoped>
.create-view {
  background-color: #fff;
  padding: 20px;
  border-radius: 4px;
}

.page-header {
  margin-bottom: 20px;
}

.page-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 500;
}
</style>