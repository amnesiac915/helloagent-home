// 类型定义

export enum ServiceType {
  CLEANING = "保洁服务",
  BEAUTY = "美容服务",
  REPAIR = "维修服务",
  ELDERLY_CARE = "老人照护",
  CHILD_CARE = "幼儿照看",
  PET_CARE = "宠物照看",
  COOKING = "烹饪服务",
  SHOPPING = "代购服务",
  OTHER = "其他服务"
}

export enum WorkerSkill {
  BASIC_CLEANING = "基础保洁",
  DEEP_CLEANING = "深度保洁",
  COOKING = "烹饪",
  ELDERLY_CARE = "老人护理",
  CHILD_CARE = "幼儿护理",
  PET_CARE = "宠物护理",
  PLUMBING = "管道维修",
  ELECTRICAL = "电器维修",
  BEAUTY = "美容美发"
}

export interface Location {
  longitude: number
  latitude: number
}

export interface WorkerInfo {
  id: string
  name: string
  gender: string
  age: number
  skills: WorkerSkill[]
  experience: number
  rating: number
  hourly_rate: number
  location?: Location
  available: boolean
  distance?: number
  description: string
  completed_orders: number
}

export interface ServiceItem {
  name: string
  description: string
  duration: number
  materials: string[]
  precautions: string[]
  cost: number
}

export interface CompanyInfo {
  company_name: string
  address: string
  location?: Location
  rating: string
  distance: string
  services: string[]
  contact_phone: string
  business_hours: string
  description: string
}

export interface BudgetInfo {
  total_labor: number
  total_materials: number
  total_emergency: number
  total: number
}

export interface WeatherInfo {
  city: string
  weather: string
  temperature: string
  humidity: string
  wind: string
  weather_impact: string
}

export interface ServicePlan {
  service_type: ServiceType
  address: string
  service_date: string
  service_time: string
  duration: number
  workers: WorkerInfo[]
  service_items: ServiceItem[]
  total_cost: number
  materials_cost: number
  labor_cost: number
  suggestions: string
  emergency_fee: number
  estimated_completion_time: string
  weather_info?: WeatherInfo
  recommended_company?: CompanyInfo
  budget?: BudgetInfo
}

export interface ServiceFormData {
  service_type: ServiceType
  address: string
  service_date: string
  service_time: string
  duration: number
  special_requirements: string[]
  worker_gender?: string
  worker_skills: WorkerSkill[]
  budget?: number
  emergency: boolean
}

export interface ServicePlanResponse {
  success: boolean
  message: string
  data?: {
    service_plan: ServicePlan
    recommended_company: CompanyInfo
  }
}

export interface WorkerSearchResponse {
  success: boolean
  message: string
  data: WorkerInfo[]
}

export interface ServiceSchedule {
  date: string
  time_slots: string[]
}

export interface ScheduleResponse {
  success: boolean
  message: string
  data: ServiceSchedule[]
}

export enum ServiceStatus {
  PENDING = "待接单",
  CONFIRMED = "已确认",
  IN_PROGRESS = "进行中",
  COMPLETED = "已完成",
  CANCELLED = "已取消"
}

export interface OrderInfo {
  order_id: string
  service_type: ServiceType
  address: string
  service_date: string
  service_time: string
  status: ServiceStatus
  total_cost: number
  workers: WorkerInfo[]
  created_at: string
}

export interface OrderResponse {
  success: boolean
  message: string
  data?: OrderInfo
}