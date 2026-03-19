import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import TradeRecordForm from '@/components/TradeRecordForm.vue'

describe('TradeRecordForm', () => {
  it('renders form fields correctly', () => {
    const wrapper = mount(TradeRecordForm, {
      global: {
        stubs: ['el-form', 'el-form-item', 'el-row', 'el-col', 'el-date-picker', 'el-time-picker', 'el-radio-group', 'el-radio', 'el-input', 'el-input-number', 'el-divider', 'el-button'],
      },
    })

    expect(wrapper.findComponent({ name: 'el-form' }).exists()).toBe(true)
  })

  it('displays correct labels in Chinese', () => {
    const wrapper = mount(TradeRecordForm, {
      global: {
        stubs: {
          'el-form': true,
          'el-form-item': {
            template: '<div><slot /><label>{{ label }}</label></div>',
            props: ['label', 'prop'],
          },
          'el-row': true,
          'el-col': true,
          'el-date-picker': true,
          'el-time-picker': true,
          'el-radio-group': true,
          'el-radio': true,
          'el-input': true,
          'el-input-number': true,
          'el-divider': true,
          'el-button': true,
        },
      },
    })

    expect(wrapper.text()).toContain('交易日期')
    expect(wrapper.text()).toContain('交易时间')
    expect(wrapper.text()).toContain('交易方向')
    expect(wrapper.text()).toContain('股票代码')
    expect(wrapper.text()).toContain('股票名称')
    expect(wrapper.text()).toContain('成交价格')
    expect(wrapper.text()).toContain('成交数量')
  })

  it('emits cancel event when cancel button is clicked', async () => {
    const wrapper = mount(TradeRecordForm, {
      global: {
        stubs: {
          'el-form': true,
          'el-form-item': true,
          'el-row': true,
          'el-col': true,
          'el-date-picker': true,
          'el-time-picker': true,
          'el-radio-group': true,
          'el-radio': true,
          'el-input': true,
          'el-input-number': true,
          'el-divider': true,
          'el-button': {
            template: '<button @click="$emit(\'click\')"><slot /></button>',
          },
        },
      },
    })

    // Find cancel button and click it
    const buttons = wrapper.findAllComponents({ name: 'el-button' })
    const cancelButton = buttons.find(b => b.text() === '取消')
    if (cancelButton) {
      await cancelButton.trigger('click')
      expect(wrapper.emitted('cancel')).toBeTruthy()
    }
  })
})