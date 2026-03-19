/**
 * TypeScript types for TradeRecord
 */

export type TradeDirection = 'buy' | 'sell'

export interface TradeRecord {
  id: number
  trade_date: string
  trade_time: string
  direction: TradeDirection
  stock_code: string
  stock_name: string
  price: number
  quantity: number
  commission?: number
  stamp_tax?: number
  transfer_fee?: number
  remark?: string
  created_at: string
  updated_at: string
}

export interface TradeRecordCreate {
  trade_date: string
  trade_time: string
  direction: TradeDirection
  stock_code: string
  stock_name: string
  price: number
  quantity: number
  commission?: number
  stamp_tax?: number
  transfer_fee?: number
  remark?: string
}

export interface TradeRecordUpdate {
  trade_date?: string
  trade_time?: string
  direction?: TradeDirection
  stock_code?: string
  stock_name?: string
  price?: number
  quantity?: number
  commission?: number
  stamp_tax?: number
  transfer_fee?: number
  remark?: string
}

export interface TradeRecordListResponse {
  items: TradeRecord[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

export interface TradeRecordQueryParams {
  page?: number
  page_size?: number
  direction?: TradeDirection
  stock_code?: string
  stock_name?: string
  start_date?: string
  end_date?: string
}

export interface ErrorResponse {
  error: string
  message: string
  detail?: string
}