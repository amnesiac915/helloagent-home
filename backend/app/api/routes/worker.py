"""工作人员相关API路由"""

from fastapi import APIRouter, HTTPException
from typing import Optional
from ...services.worker_service import get_worker_service

router = APIRouter(prefix="/worker", tags=["工作人员"])


@router.get(
    "/{worker_id}",
    summary="获取工作人员详情",
    description="根据工作人员ID获取详细信息"
)
async def get_worker_detail(worker_id: str):
    """
    获取工作人员详情

    Args:
        worker_id: 工作人员ID

    Returns:
        工作人员详情
    """
    try:
        service = get_worker_service()
        worker = service.get_worker_by_id(worker_id)

        if not worker:
            raise HTTPException(status_code=404, detail="工作人员不存在")

        return {
            "success": True,
            "message": "获取工作人员详情成功",
            "data": worker
        }

    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ 获取工作人员详情失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"获取工作人员详情失败: {str(e)}"
        )


@router.get(
    "/",
    summary="获取所有工作人员",
    description="获取系统中所有工作人员的列表"
)
async def get_all_workers():
    """
    获取所有工作人员

    Returns:
        工作人员列表
    """
    try:
        service = get_worker_service()

        return {
            "success": True,
            "message": "获取工作人员列表成功",
            "data": service.get_all_workers()
        }

    except Exception as e:
        print(f"❌ 获取工作人员列表失败: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"获取工作人员列表失败: {str(e)}"
        )