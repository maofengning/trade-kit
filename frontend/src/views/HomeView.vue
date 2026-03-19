<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import TradeRecordList from '@/components/TradeRecordList.vue'
import SearchFilter from '@/components/SearchFilter.vue'
import ConfirmDialog from '@/components/ConfirmDialog.vue'
import { useTradeRecordsStore } from '@/stores/tradeRecords'
import type { TradeDirection } from '@/types/tradeRecord'

const router = useRouter()
const store = useTradeRecordsStore()

// Filter state
const direction = ref<TradeDirection | undefined>()
const stockCode = ref('')
const stockName = ref('')
const startDate = ref('')
const endDate = ref('')

// Delete confirmation
const showDeleteConfirm = ref(false)
const recordToDelete = ref<number | null>(null)

// Load records on mount
onMounted(() => {
  loadRecords()
})

// Watch for page changes
watch(
  () => store.page,
  () => {
    loadRecords()
  }
)

// Load records with filters
async function loadRecords() {
  try {
    await store.fetchRecords({
      direction: direction.value,
      stock_code: stockCode.value || undefined,
      stock_name: stockName.value || undefined,
      start_date: startDate.value || undefined,
      end_date: endDate.value || undefined,
    })
  } catch {
    ElMessage.error(store.error || '获取交易记录失败')
  }
}

// Handle search
function handleSearch() {
  store.setPage(1)
  loadRecords()
}

// Handle reset
function handleReset() {
  direction.value = undefined
  stockCode.value = ''
  stockName.value = ''
  startDate.value = ''
  endDate.value = ''
  store.setPage(1)
  loadRecords()
}

// Handle view
function handleView(id: number) {
  router.push(`/detail/${id}`)
}

// Handle edit
function handleEdit(id: number) {
  router.push(`/edit/${id}`)
}

// Handle delete click
function handleDeleteClick(id: number) {
  recordToDelete.value = id
  showDeleteConfirm.value = true
}

// Handle delete confirm
async function handleDeleteConfirm() {
  if (!recordToDelete.value) return

  try {
    await store.deleteRecord(recordToDelete.value)
    ElMessage.success('记录删除成功')
  } catch {
    ElMessage.error(store.error || '删除失败，请重试')
  } finally {
    recordToDelete.value = null
  }
}

// Handle page change
function handlePageChange(page: number) {
  store.setPage(page)
}

// Navigate to create page
function goCreate() {
  router.push('/create')
}
</script>

<template>
  <div class="home-view">
    <div class="page-header">
      <h2>交易记录列表</h2>
      <el-button type="primary" @click="goCreate">
        <el-icon><Plus /></el-icon>
        新增记录
      </el-button>
    </div>

    <SearchFilter
      v-model:direction="direction"
      v-model:stock-code="stockCode"
      v-model:stock-name="stockName"
      v-model:start-date="startDate"
      v-model:end-date="endDate"
      @search="handleSearch"
      @reset="handleReset"
    />

    <TradeRecordList
      :records="store.records"
      :loading="store.loading"
      @view="handleView"
      @edit="handleEdit"
      @delete="handleDeleteClick"
    />

    <div v-if="store.total > 0" class="pagination-container">
      <el-pagination
        v-model:current-page="store.page"
        :page-size="store.pageSize"
        :total="store.total"
        layout="total, prev, pager, next, jumper"
        @current-change="handlePageChange"
      />
    </div>

    <ConfirmDialog
      v-model:visible="showDeleteConfirm"
      message="确定要删除该条股票交易记录吗？删除后不可恢复"
      confirm-text="确定"
      cancel-text="取消"
      @confirm="handleDeleteConfirm"
    />
  </div>
</template>

<style scoped>
.home-view {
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

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>