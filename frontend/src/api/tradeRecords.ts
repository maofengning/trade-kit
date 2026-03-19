/**
 * Trade records API module
 */

import apiClient from './client'
import type {
  TradeRecord,
  TradeRecordCreate,
  TradeRecordUpdate,
  TradeRecordListResponse,
  TradeRecordQueryParams,
  ErrorResponse,
} from '@/types/tradeRecord'

/**
 * Get trade records list with pagination and filters
 */
export async function getTradeRecords(
  params: TradeRecordQueryParams = {}
): Promise<TradeRecordListResponse> {
  const response = await apiClient.get<TradeRecordListResponse>('/trade-records', { params })
  return response.data
}

/**
 * Get a single trade record by ID
 */
export async function getTradeRecord(id: number): Promise<TradeRecord> {
  const response = await apiClient.get<TradeRecord>(`/trade-records/${id}`)
  return response.data
}

/**
 * Create a new trade record
 */
export async function createTradeRecord(data: TradeRecordCreate): Promise<TradeRecord> {
  const response = await apiClient.post<TradeRecord>('/trade-records', data)
  return response.data
}

/**
 * Update an existing trade record
 */
export async function updateTradeRecord(id: number, data: TradeRecordUpdate): Promise<TradeRecord> {
  const response = await apiClient.put<TradeRecord>(`/trade-records/${id}`, data)
  return response.data
}

/**
 * Delete a trade record
 */
export async function deleteTradeRecord(id: number): Promise<void> {
  await apiClient.delete(`/trade-records/${id}`)
}