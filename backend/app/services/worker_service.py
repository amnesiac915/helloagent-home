"""工作人员服务"""

import random
from typing import List, Optional
from ..models.schemas import WorkerInfo, WorkerSkill, Location
from ..services.amap_service import get_amap_service
from ..config import get_settings


class WorkerService:
    """工作人员服务类"""

    def __init__(self):
        """初始化服务"""
        self.settings = get_settings()
        self.amap_service = get_amap_service()

        # 模拟工作人员数据库
        self.workers = self._initialize_workers()

    def _initialize_workers(self) -> List[WorkerInfo]:
        """初始化工作人员数据"""
        workers = [
            WorkerInfo(
                id="w001",
                name="张阿姨",
                gender="女性",
                age=45,
                skills=[WorkerSkill.BASIC_CLEANING, WorkerSkill.DEEP_CLEANING, WorkerSkill.COOKING],
                experience=8,
                rating=4.8,
                hourly_rate=50,
                location=Location(longitude=116.4074, latitude=39.9042),
                available=True,
                description="专业保洁8年经验，擅长深度清洁和厨房整理",
                completed_orders=320
            ),
            WorkerInfo(
                id="w002",
                name="李师傅",
                gender="男性",
                age=38,
                skills=[WorkerSkill.PLUMBING, WorkerSkill.ELECTRICAL],
                experience=12,
                rating=4.9,
                hourly_rate=80,
                location=Location(longitude=116.3971, latitude=39.9165),
                available=True,
                description="专业维修师傅，擅长水电维修和家电安装",
                completed_orders=450
            ),
            WorkerInfo(
                id="w003",
                name="王护士",
                gender="女性",
                age=32,
                skills=[WorkerSkill.ELDERLY_CARE, WorkerSkill.CHILD_CARE],
                experience=6,
                rating=4.7,
                hourly_rate=60,
                location=Location(longitude=116.4164, latitude=39.9289),
                available=True,
                description="专业护理人员，有医院工作经验",
                completed_orders=180
            ),
            WorkerInfo(
                id="w004",
                name="陈美容师",
                gender="女性",
                age=28,
                skills=[WorkerSkill.BEAUTY],
                experience=5,
                rating=4.6,
                hourly_rate=70,
                location=Location(longitude=116.4864, latitude=39.9054),
                available=True,
                description="专业美容师，擅长护肤和美发",
                completed_orders=150
            ),
            WorkerInfo(
                id="w005",
                name="赵阿姨",
                gender="女性",
                age=42,
                skills=[WorkerSkill.BASIC_CLEANING, WorkerSkill.PET_CARE],
                experience=7,
                rating=4.5,
                hourly_rate=45,
                location=Location(longitude=116.3584, latitude=39.9375),
                available=True,
                description="爱宠人士，擅长宠物照看和家庭清洁",
                completed_orders=280
            ),
            WorkerInfo(
                id="w006",
                name="刘大厨",
                gender="男性",
                age=35,
                skills=[WorkerSkill.COOKING],
                experience=10,
                rating=4.8,
                hourly_rate=65,
                location=Location(longitude=116.3289, latitude=39.9138),
                available=True,
                description="专业厨师，擅长各种菜系烹饪",
                completed_orders=220
            ),
            WorkerInfo(
                id="w007",
                name="孙阿姨",
                gender="女性",
                age=50,
                skills=[WorkerSkill.ELDERLY_CARE, WorkerSkill.CHILD_CARE],
                experience=15,
                rating=4.9,
                hourly_rate=55,
                location=Location(longitude=116.4331, latitude=39.9098),
                available=True,
                description="经验丰富的育儿嫂和老人护理",
                completed_orders=380
            )
        ]
        return workers

    def search_workers(
        self,
        skills: List[WorkerSkill],
        location: str,
        date: str,
        time: str,
        max_distance: Optional[float] = None
    ) -> List[WorkerInfo]:
        """
        搜索符合条件的工作人员

        Args:
            skills: 所需技能
            location: 服务地点
            date: 服务日期
            time: 服务时间
            max_distance: 最大距离(公里)

        Returns:
            工作人员列表
        """
        try:
            # 获取服务地点坐标
            service_location = self.amap_service.geocode(location)
            if not service_location:
                print(f"❌ 无法解析地址: {location}")
                return []

            if max_distance is None:
                max_distance = self.settings.service_radius

            # 筛选工作人员
            suitable_workers = []

            for worker in self.workers:
                # 检查技能匹配
                if not any(skill in worker.skills for skill in skills):
                    continue

                # 检查可用性
                if not worker.available:
                    continue

                # 计算距离
                if worker.location:
                    distance = self.amap_service.calculate_distance(service_location, worker.location)
                    worker.distance = distance

                    # 检查距离限制
                    if distance > max_distance:
                        continue

                suitable_workers.append(worker)

            # 按评分和距离排序
            suitable_workers.sort(key=lambda w: (-w.rating, w.distance or float('inf')))

            return suitable_workers[:self.settings.max_workers_per_service]

        except Exception as e:
            print(f"❌ 搜索工作人员失败: {str(e)}")
            return []

    def get_worker_by_id(self, worker_id: str) -> Optional[WorkerInfo]:
        """根据ID获取工作人员信息"""
        for worker in self.workers:
            if worker.id == worker_id:
                return worker
        return None

    def calculate_service_cost(self, workers: List[WorkerInfo], duration: int) -> int:
        """
        计算服务费用

        Args:
            workers: 工作人员列表
            duration: 服务时长(小时)

        Returns:
            总费用
        """
        total_cost = 0
        for worker in workers:
            total_cost += worker.hourly_rate * duration

        return total_cost

    def get_all_workers(self) -> List[WorkerInfo]:
        """获取所有工作人员"""
        return self.workers


# 全局服务实例
_worker_service = None


def get_worker_service() -> WorkerService:
    """获取工作人员服务实例(单例模式)"""
    global _worker_service

    if _worker_service is None:
        _worker_service = WorkerService()

    return _worker_service