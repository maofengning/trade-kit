/**
 * Vue Router configuration
 */

import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    component: () => import('@/views/HomeView.vue'),
    meta: { title: '交易记录列表' },
  },
  {
    path: '/create',
    name: 'create',
    component: () => import('@/views/CreateView.vue'),
    meta: { title: '新增交易记录' },
  },
  {
    path: '/edit/:id',
    name: 'edit',
    component: () => import('@/views/EditView.vue'),
    meta: { title: '编辑交易记录' },
  },
  {
    path: '/detail/:id',
    name: 'detail',
    component: () => import('@/views/DetailView.vue'),
    meta: { title: '交易记录详情' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// Update page title on navigation
router.beforeEach((to) => {
  document.title = `${to.meta.title || '交易记录'} - Trade Kit`
})

export default router