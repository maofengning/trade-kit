/**
 * Trade records Pinia store
 */

import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type {
  TradeRecord,
  TradeRecordCreate,
  TradeRecordUpdate,
  TradeRecordQueryParams,
} from '@/types/tradeRecord'
import * as api from '@/api/tradeRecords'

export const useTradeRecordsStore = defineStore('tradeRecords', () => {
  // State
  const records = ref<TradeRecord[]>([])
  const currentRecord = ref<TradeRecord | null>(null)
  const total = ref(0)
  const page = ref(1)
  const pageSize = ref(10)
  const loading = ref(false)
  const error = ref<string | null>(null)

  // Query params for filtering
  const queryParams = ref<TradeRecordQueryParams>({})

  // Computed
  const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

  // Actions
  async function fetchRecords(params: TradeRecordQueryParams = {}) {
    loading.value = true
    error.value = null

    try {
      queryParams.value = params
      const response = await api.getTradeRecords({
        page: page.value,
        page_size: pageSize.value,
        ...params,
      })

      records.value = response.items
      total.value = response.total
      page.value = response.page
      pageSize.value = response.page_size
    } catch (e: any) {
      error.value = e.response?.data?.message || '获取交易记录失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function fetchRecord(id: number) {
    loading.value = true
    error.value = null

    try {
      currentRecord.value = await api.getTradeRecord(id)
    } catch (e: any) {
      error.value = e.response?.data?.message || '获取交易记录详情失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function createRecord(data: TradeRecordCreate) {
    loading.value = true
    error.value = null

    try {
      const record = await api.createTradeRecord(data)
      records.value.unshift(record)
      total.value += 1
      return record
    } catch (e: any) {
      error.value = e.response?.data?.message || '创建交易记录失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function updateRecord(id: number, data: TradeRecordUpdate) {
    loading.value = true
    error.value = null

    try {
      const record = await api.updateTradeRecord(id, data)
      const index = records.value.findIndex((r) => r.id === id)
      if (index !== -1) {
        records.value[index] = record
      }
      if (currentRecord.value?.id === id) {
        currentRecord.value = record
      }
      return record
    } catch (e: any) {
      error.value = e.response?.data?.message || '更新交易记录失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function deleteRecord(id: number) {
    loading.value = true
    error.value = null

    try {
      await api.deleteTradeRecord(id)
      records.value = records.value.filter((r) => r.id !== id)
      total.value -= 1
      if (currentRecord.value?.id === id) {
        currentRecord.value = null
      }
    } catch (e: any) {
      error.value = e.response?.data?.message || '删除交易记录失败'
      throw e
    } finally {
      loading.value = false
    }
  }

  function setPage(newPage: number) {
    page.value = newPage
  }

  function setPageSize(newPageSize: number) {
    pageSize.value = newPageSize
    page.value = 1
  }

  function clearError() {
    error.value = null
  }

  function reset() {
    records.value = []
    currentRecord.value = null
    total.value = 0
    page.value = 1
    pageSize.value = 10
    queryParams.value = {}
    loading.value = false
    error.value = null
  }

  return {
    // State
    records,
    currentRecord,
    total,
    page,
    pageSize,
    loading,
    error,
    queryParams,
    // Computed
    totalPages,
    // Actions
    fetchRecords,
    fetchRecord,
    createRecord,
    updateRecord,
    deleteRecord,
    setPage,
    setPageSize,
    clearError,
    reset,
  }
})