"""数据模型定义"""

from typing import List, Optional, Union, Dict, Any
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import Enum


class ServiceType(str, Enum):
    """家政服务类型"""
    CLEANING = "保洁服务"
    BEAUTY = "美容服务"
    REPAIR = "维修服务"
    ELDERLY_CARE = "老人照护"
    CHILD_CARE = "幼儿照看"
    PET_CARE = "宠物照看"
    COOKING = "烹饪服务"
    SHOPPING = "代购服务"
    OTHER = "其他服务"


class ServiceStatus(str, Enum):
    """服务状态"""
    PENDING = "待接单"
    CONFIRMED = "已确认"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"
    CANCELLED = "已取消"


class WorkerSkill(str, Enum):
    """工作人员技能"""
    BASIC_CLEANING = "基础保洁"
    DEEP_CLEANING = "深度保洁"
    COOKING = "烹饪"
    ELDERLY_CARE = "老人护理"
    CHILD_CARE = "幼儿护理"
    PET_CARE = "宠物护理"
    PLUMBING = "管道维修"
    ELECTRICAL = "电器维修"
    BEAUTY = "美容美发"


# ============ 请求模型 ============

class ServiceRequest(BaseModel):
    """家政服务请求"""
    service_type: ServiceType = Field(..., description="服务类型")
    address: str = Field(..., description="服务地址")
    service_date: str = Field(..., description="服务日期 YYYY-MM-DD")
    service_time: str = Field(..., description="服务时间 HH:MM")
    duration: int = Field(default=2, description="服务时长(小时)", ge=1, le=8)
    special_requirements: List[str] = Field(default=[], description="特殊要求")
    worker_gender: Optional[str] = Field(default=None, description="工作人员性别偏好")
    worker_skills: List[WorkerSkill] = Field(default=[], description="所需技能")
    budget: Optional[int] = Field(default=None, description="预算(元)")
    emergency: bool = Field(default=False, description="是否紧急服务")

    class Config:
        json_schema_extra = {
            "example": {
                "service_type": "保洁服务",
                "address": "北京市朝阳区xxx小区1号楼101",
                "service_date": "2025-06-01",
                "service_time": "09:00",
                "duration": 3,
                "special_requirements": ["需要自带清洁工具", "家有宠物需注意"],
                "worker_gender": "女性",
                "worker_skills": ["基础保洁", "深度保洁"],
                "budget": 200,
                "emergency": False
            }
        }


class WorkerSearchRequest(BaseModel):
    """工作人员搜索请求"""
    skills: List[WorkerSkill] = Field(..., description="所需技能")
    location: str = Field(..., description="服务地点")
    date: str = Field(..., description="服务日期")
    time: str = Field(..., description="服务时间")


# ============ 响应模型 ============

class Location(BaseModel):
    """地理位置"""
    longitude: float = Field(..., description="经度")
    latitude: float = Field(..., description="纬度")


class WorkerInfo(BaseModel):
    """工作人员信息"""
    id: str = Field(..., description="工作人员ID")
    name: str = Field(..., description="姓名")
    gender: str = Field(..., description="性别")
    age: int = Field(..., description="年龄")
    skills: List[WorkerSkill] = Field(..., description="技能列表")
    experience: int = Field(..., description="工作经验(年)")
    rating: float = Field(..., description="评分", ge=0, le=5)
    hourly_rate: int = Field(..., description="时薪(元)")
    location: Optional[Location] = Field(default=None, description="当前位置")
    available: bool = Field(..., description="是否可用")
    distance: Optional[float] = Field(default=None, description="距离(公里)")
    description: Optional[str] = Field(default="", description="个人描述")
    completed_orders: int = Field(default=0, description="完成订单数")


class ServiceItem(BaseModel):
    """服务项目"""
    name: str = Field(..., description="项目名称")
    description: str = Field(..., description="项目描述")
    duration: int = Field(..., description="预计时长(分钟)")
    materials: List[str] = Field(default=[], description="所需材料")
    precautions: List[str] = Field(default=[], description="注意事项")
    cost: int = Field(default=0, description="项目费用")

    @field_validator('duration', 'cost', mode='before')
    @classmethod
    def validate_numeric_fields(cls, v):
        """验证数值字段，确保是整数"""
        if isinstance(v, float):
            return int(v)
        return v


class CompanyInfo(BaseModel):
    """家政公司信息"""
    company_name: str = Field(..., description="公司名称")
    address: str = Field(..., description="公司地址")
    location: Optional[Location] = Field(default=None, description="公司位置坐标")
    rating: str = Field(..., description="评分")
    distance: str = Field(..., description="距离")
    services: List[str] = Field(..., description="提供的服务")
    contact_phone: str = Field(..., description="联系电话")
    business_hours: str = Field(..., description="营业时间")
    description: str = Field(..., description="公司描述")


class BudgetInfo(BaseModel):
    """预算信息"""
    total_labor: int = Field(..., description="人工总费用")
    total_materials: int = Field(..., description="材料总费用")
    total_emergency: int = Field(..., description="加急总费用")
    total: int = Field(..., description="总费用")


class WeatherInfo(BaseModel):
    """天气信息"""
    city: str = Field(..., description="城市")
    weather: str = Field(..., description="天气状况")
    temperature: str = Field(..., description="温度")
    humidity: str = Field(..., description="湿度")
    wind: str = Field(..., description="风力")
    weather_impact: str = Field(..., description="天气对服务的影响和建议")


class ServicePlan(BaseModel):
    """服务计划"""
    service_type: ServiceType = Field(..., description="服务类型")
    address: str = Field(..., description="服务地址")
    service_date: str = Field(..., description="服务日期")
    service_time: str = Field(..., description="服务时间")
    duration: int = Field(..., description="总时长(小时)")
    workers: List[WorkerInfo] = Field(..., description="推荐工作人员")
    service_items: List[ServiceItem] = Field(..., description="服务项目明细")
    total_cost: int = Field(..., description="总费用(元)")
    materials_cost: int = Field(default=0, description="材料费用(元)")
    labor_cost: int = Field(..., description="人工费用(元)")
    suggestions: str = Field(..., description="服务建议")
    emergency_fee: int = Field(default=0, description="加急费用")
    estimated_completion_time: str = Field(..., description="预计完成时间")
    weather_info: Optional[WeatherInfo] = Field(default=None, description="天气信息")
    recommended_company: Optional[CompanyInfo] = Field(default=None, description="推荐家政公司")
    budget: Optional[BudgetInfo] = Field(default=None, description="预算信息")


class ServicePlanResponse(BaseModel):
    """服务计划响应"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="消息")
    data: Optional[Dict[str, Any]] = Field(default=None, description="服务计划数据，包含service_plan和recommended_company")


class WorkerSearchResponse(BaseModel):
    """工作人员搜索响应"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="消息")
    data: List[WorkerInfo] = Field(default=[], description="工作人员列表")


class ServiceSchedule(BaseModel):
    """服务日程"""
    date: str = Field(..., description="日期")
    time_slots: List[str] = Field(..., description="可用时间段")


class ScheduleResponse(BaseModel):
    """日程查询响应"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="消息")
    data: List[ServiceSchedule] = Field(default=[], description="日程列表")


class OrderInfo(BaseModel):
    """订单信息"""
    order_id: str = Field(..., description="订单ID")
    service_type: ServiceType = Field(..., description="服务类型")
    address: str = Field(..., description="服务地址")
    service_date: str = Field(..., description="服务日期")
    service_time: str = Field(..., description="服务时间")
    status: ServiceStatus = Field(..., description="订单状态")
    total_cost: int = Field(..., description="总费用")
    workers: List[WorkerInfo] = Field(default=[], description="工作人员")
    created_at: str = Field(..., description="创建时间")


class OrderResponse(BaseModel):
    """订单响应"""
    success: bool = Field(..., description="是否成功")
    message: str = Field(default="", description="消息")
    data: Optional[OrderInfo] = Field(default=None, description="订单数据")


# ============ 错误响应 ============

class ErrorResponse(BaseModel):
    """错误响应"""
    success: bool = Field(default=False, description="是否成功")
    message: str = Field(..., description="错误消息")
    error_code: Optional[str] = Field(default=None, description="错误代码")