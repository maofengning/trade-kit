<script setup lang="ts">
import { ref } from 'vue'
import { ElMessageBox } from 'element-plus'

const props = defineProps<{
  title?: string
  message: string
  confirmText?: string
  cancelText?: string
}>()

const emit = defineEmits<{
  confirm: []
  cancel: []
}>()

const visible = defineModel<boolean>('visible', { default: false })

// Handle confirm
const handleConfirm = () => {
  emit('confirm')
  visible.value = false
}

// Handle cancel
const handleCancel = () => {
  emit('cancel')
  visible.value = false
}
</script>

<template>
  <el-dialog
    v-model="visible"
    :title="title || '确认'"
    width="400px"
    :close-on-click-modal="false"
  >
    <p>{{ message }}</p>
    <template #footer>
      <el-button @click="handleCancel">{{ cancelText || '取消' }}</el-button>
      <el-button type="primary" @click="handleConfirm">
        {{ confirmText || '确定' }}
      </el-button>
    </template>
  </el-dialog>
</template>

<style scoped>
p {
  margin: 0;
  line-height: 1.6;
}
</style>