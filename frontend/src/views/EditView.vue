<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import TradeRecordForm from '@/components/TradeRecordForm.vue'
import { useTradeRecordsStore } from '@/stores/tradeRecords'

const router = useRouter()
const route = useRoute()
const store = useTradeRecordsStore()

// Record ID from route
const recordId = computed(() => Number(route.params.id))

// Unsaved changes warning
const hasUnsavedChanges = ref(false)
const showLeaveConfirm = ref(false)
const pendingNavigation = ref<string | null>(null)

// Load record on mount
onMounted(async () => {
  try {
    await store.fetchRecord(recordId.value)
  } catch {
    ElMessage.error('获取交易记录失败')
    router.push('/')
  }
})

// Handle form submit
async function handleSubmit(data: any) {
  try {
    await store.updateRecord(recordId.value, data)
    ElMessage.success('记录修改成功')
    hasUnsavedChanges.value = false
    router.push('/')
  } catch {
    ElMessage.error(store.error || '修改失败，请重试')
  }
}

// Handle cancel
function handleCancel() {
  if (hasUnsavedChanges.value) {
    showLeaveConfirm.value = true
  } else {
    router.push('/')
  }
}

// Handle leave confirm
function handleLeaveConfirm() {
  showLeaveConfirm.value = false
  hasUnsavedChanges.value = false
  router.push('/')
}

// Handle leave cancel
function handleLeaveCancel() {
  showLeaveConfirm.value = false
  pendingNavigation.value = null
}
</script>

<template>
  <div class="edit-view">
    <div class="page-header">
      <h2>编辑交易记录</h2>
    </div>

    <el-card v-if="store.currentRecord">
      <TradeRecordForm
        :model-value="store.currentRecord"
        :is-edit="true"
        @submit="handleSubmit"
        @cancel="handleCancel"
      />
    </el-card>

    <ConfirmDialog
      v-model:visible="showLeaveConfirm"
      message="有未保存的修改，确定离开吗？"
      confirm-text="确定离开"
      cancel-text="继续编辑"
      @confirm="handleLeaveConfirm"
      @cancel="handleLeaveCancel"
    />
  </div>
</template>

<style scoped>
.edit-view {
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