"""家政服务API路由"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional, Dict, Any
from ...models.schemas import (
    ServiceRequest,
    ServicePlanResponse,
    WorkerSearchRequest,
    WorkerSearchResponse,
    ScheduleResponse,
    ErrorResponse,
    OrderInfo,
    OrderResponse,
    ServiceStatus,
    ServicePlan
)
from ...agents.service_planner_agent import get_service_planner_agent
from ...services.worker_service import get_worker_service

router = APIRouter(prefix="/service", tags=["家政服务"])


@router.post(
    "/plan",
    response_model=ServicePlanResponse,
    summary="生成服务计划",
    description="根据用户需求生成详细的家政服务计划和推荐公司"
)
async def plan_service(request: ServiceRequest):
    """
    生成家政服务计划

    Args:
        request: 服务请求参数

    Returns:
        包含服务计划和推荐公司的响应
    """
    try:
        print(f"\n{'='*60}")
        print(f"📥 收到家政服务规划请求:")
        print(f"   服务类型: {request.service_type}")
        print(f"   服务地址: {request.address}")
        print(f"   服务时间: {request.service_date} {request.service_time}")
        print(f"   服务时长: {request.duration}小时")
        print(f"{'='*60}\n")

        # 获取Agent实例
        print("🔄 获取多智能体系统实例...")
        agent = get_service_planner_agent()

        # 生成服务计划和推荐公司
        print("🚀 开始生成服务计划和推荐公司...")
        result = agent.plan_service(request)

        print("✅ 服务计划和推荐公司生成成功,准备返回响应\n")

        return ServicePlanResponse(
            success=True,
            message="服务计划和推荐公司生成成功",
            data=result  # 直接返回整个结果字典
        )

    except Exception as e:
        print(f"❌ 生成服务计划失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"生成服务计划失败: {str(e)}"
        )


@router.post(
    "/workers/search",
    response_model=WorkerSearchResponse,
    summary="搜索工作人员",
    description="根据技能和位置搜索合适的工作人员"
)
async def search_workers(request: WorkerSearchRequest):
    """
    搜索工作人员

    Args:
        request: 搜索请求

    Returns:
        工作人员列表
    """
    try:
        service = get_worker_service()

        workers = service.search_workers(
            skills=request.skills,
            location=request.location,
            date=request.date,
            time=request.time
        )

        return WorkerSearchResponse(
            success=True,
            message=f"找到 {len(workers)} 名工作人员",
            data=workers
        )

    except Exception as e:
        print(f"❌ 搜索工作人员失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"搜索工作人员失败: {str(e)}"
        )


@router.get(
    "/schedule",
    response_model=ScheduleResponse,
    summary="查询可用日程",
    description="查询指定日期范围内的可用服务时间段"
)
async def get_schedule(
    date: str = Query(..., description="查询日期 YYYY-MM-DD"),
    days: int = Query(7, description="查询天数", ge=1, le=30)
):
    """
    查询可用日程

    Args:
        date: 起始日期
        days: 查询天数

    Returns:
        可用日程列表
    """
    try:
        # 模拟可用时间段
        from datetime import datetime, timedelta
        import random

        start_date = datetime.strptime(date, "%Y-%m-%d")
        schedules = []

        for i in range(days):
            current_date = start_date + timedelta(days=i)

            # 生成随机可用时间段
            time_slots = []
            for hour in [9, 10, 14, 15, 16]:  # 上午9-11点,下午2-5点
                if random.random() > 0.3:  # 70%的概率可用
                    time_slots.append(f"{hour:02d}:00")

            schedules.append({
                "date": current_date.strftime("%Y-%m-%d"),
                "time_slots": time_slots
            })

        return ScheduleResponse(
            success=True,
            message="日程查询成功",
            data=schedules
        )

    except Exception as e:
        print(f"❌ 查询日程失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"查询日程失败: {str(e)}"
        )


@router.post(
    "/order",
    response_model=OrderResponse,
    summary="创建订单",
    description="根据服务计划创建订单"
)
async def create_order(service_plan: ServicePlan):
    """
    创建订单

    Args:
        service_plan: 服务计划

    Returns:
        订单信息
    """
    try:
        import uuid
        from datetime import datetime

        order_id = str(uuid.uuid4())[:8]

        order_info = OrderInfo(
            order_id=order_id,
            service_type=service_plan.service_type,
            address=service_plan.address,
            service_date=service_plan.service_date,
            service_time=service_plan.service_time,
            status=ServiceStatus.PENDING,
            total_cost=service_plan.total_cost,
            workers=service_plan.workers,
            created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        return OrderResponse(
            success=True,
            message="订单创建成功",
            data=order_info
        )

    except Exception as e:
        print(f"❌ 创建订单失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"创建订单失败: {str(e)}"
        )


@router.get(
    "/health",
    summary="健康检查",
    description="检查家政服务是否正常"
)
async def health_check():
    """健康检查"""
    try:
        agent = get_service_planner_agent()

        return {
            "status": "healthy",
            "service": "home-service",
            "agent_name": agent.planner_agent.name,
            "workers_count": len(agent.worker_service.workers)
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"服务不可用: {str(e)}"
        )