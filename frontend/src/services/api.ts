import axios from 'axios'
import type {
  ServiceFormData,
  ServicePlanResponse,
  WorkerSearchResponse,
  ScheduleResponse,
  OrderResponse,
  ServicePlan,
  WorkerSkill
} from '@/types'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2分钟超时
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
apiClient.interceptors.request.use(
  (config) => {
    console.log('发送请求:', config.method?.toUpperCase(), config.url)
    return config
  },
  (error) => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
apiClient.interceptors.response.use(
  (response) => {
    console.log('收到响应:', response.status, response.config.url)
    return response
  },
  (error) => {
    console.error('响应错误:', error.response?.status, error.message)
    return Promise.reject(error)
  }
)

/**
 * 生成家政服务计划
 */
export async function generateServicePlan(formData: ServiceFormData): Promise<ServicePlanResponse> {
  try {
    const response = await apiClient.post<ServicePlanResponse>('/api/service/plan', formData)
    return response.data
  } catch (error: any) {
    console.error('生成服务计划失败:', error)
    throw new Error(error.response?.data?.detail || error.message || '生成服务计划失败')
  }
}

/**
 * 搜索工作人员
 */
export async function searchWorkers(skills: WorkerSkill[], location: string, date: string, time: string): Promise<WorkerSearchResponse> {
  try {
    const response = await apiClient.post<WorkerSearchResponse>('/api/service/workers/search', {
      skills,
      location,
      date,
      time
    })
    return response.data
  } catch (error: any) {
    console.error('搜索工作人员失败:', error)
    throw new Error(error.response?.data?.detail || error.message || '搜索工作人员失败')
  }
}

/**
 * 查询可用日程
 */
export async function getServiceSchedule(date: string, days: number = 7): Promise<ScheduleResponse> {
  try {
    const response = await apiClient.get<ScheduleResponse>('/api/service/schedule', {
      params: { date, days }
    })
    return response.data
  } catch (error: any) {
    console.error('查询日程失败:', error)
    throw new Error(error.response?.data?.detail || error.message || '查询日程失败')
  }
}

/**
 * 创建订单
 */
export async function createOrder(servicePlan: ServicePlan): Promise<OrderResponse> {
  try {
    const response = await apiClient.post<OrderResponse>('/api/service/order', servicePlan)

    // 检查响应结构，确保包含 success 字段
    if (response.data && typeof response.data.success !== 'undefined') {
      return response.data
    } else {
      // 如果响应结构不符合预期，手动构造 OrderResponse
      console.warn('订单创建响应结构不符合预期，手动构造响应:', response.data)
      return {
        success: true, // 假设创建成功，因为如果没有错误就是成功的
        message: '订单创建成功',
        data: response.data
      }
    }
  } catch (error: any) {
    console.error('创建订单失败:', error)

    // 处理不同的错误响应结构
    if (error.response && error.response.data) {
      const errorData = error.response.data

      // 如果错误响应已经包含 success 字段，直接返回
      if (typeof errorData.success !== 'undefined') {
        return errorData
      }

      // 否则构造标准的错误响应
      throw new Error(errorData.detail || errorData.message || error.message || '创建订单失败')
    } else {
      throw new Error(error.message || '创建订单失败')
    }
  }
}

/**
 * 获取所有工作人员
 */
export async function getAllWorkers(): Promise<WorkerSearchResponse> {
  try {
    const response = await apiClient.get<WorkerSearchResponse>('/api/worker/')
    return response.data
  } catch (error: any) {
    console.error('获取工作人员列表失败:', error)
    throw new Error(error.response?.data?.detail || error.message || '获取工作人员列表失败')
  }
}

/**
 * 健康检查
 */
export async function healthCheck(): Promise<any> {
  try {
    const response = await apiClient.get('/health')
    return response.data
  } catch (error: any) {
    console.error('健康检查失败:', error)
    throw new Error(error.message || '健康检查失败')
  }
}

export default apiClient