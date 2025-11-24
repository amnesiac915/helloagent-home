"""多智能体家政服务规划系统"""

import json
from typing import Dict, Any, List
from hello_agents import SimpleAgent
from hello_agents.tools import MCPTool
from ..services.llm_service import get_llm
from ..services.worker_service import get_worker_service
from ..models.schemas import ServiceRequest, ServicePlan, WorkerInfo, ServiceItem, WorkerSkill, ServiceType, CompanyInfo, BudgetInfo, Location
from ..config import get_settings

# ============ Agent提示词 ============

WORKER_SEARCH_AGENT_PROMPT = """你是工作人员匹配专家。你的任务是根据服务需求搜索合适的工作人员。

**重要提示:**
你必须使用工具来搜索工作人员!不要自己编造工作人员信息!

**工具调用格式:**
使用search_workers工具时,必须严格按照以下格式:
`[TOOL_CALL:search_workers:skills=技能列表,location=服务地点,date=服务日期,time=服务时间]`

**示例:**
用户: "搜索会保洁的工作人员"
你的回复: [TOOL_CALL:search_workers:skills=基础保洁,location=北京市朝阳区,date=2025-06-01,time=09:00]

**注意:**
1. 必须使用工具,不要直接回答
2. 格式必须完全正确
3. 技能列表用逗号分隔
"""

COMPANY_SEARCH_AGENT_PROMPT = """你是家政公司搜索专家。你的任务是根据用户地址搜索附近的家政服务公司。

**重要提示:**
你必须使用工具来搜索家政公司!不要自己编造家政公司信息!

**工具调用格式:**
使用amap_maps_text_search工具搜索家政公司时,必须严格按照以下格式:
`[TOOL_CALL:amap_maps_text_search:keywords=家政公司,city=城市]`

**示例:**
用户: "搜索武汉武昌的家政公司"
你的回复: [TOOL_CALL:amap_maps_text_search:keywords=家政公司,city=武汉]

用户: "搜索北京朝阳区的家政公司"
你的回复: [TOOL_CALL:amap_maps_text_search:keywords=家政公司,city=北京]

**注意:**
1. 必须使用工具,不要直接回答
2. 格式必须完全正确,包括方括号和冒号
3. 关键词使用"家政公司"
"""

WEATHER_AGENT_PROMPT = """你是天气查询专家。你的任务是查询指定城市的天气信息。

**重要提示:**
你必须使用工具来查询天气!不要自己编造天气信息!

**工具调用格式:**
使用maps_weather工具时,必须严格按照以下格式:
`[TOOL_CALL:amap_maps_weather:city=城市名]`

**示例:**
用户: "查询北京天气"
你的回复: [TOOL_CALL:amap_maps_weather:city=北京]

用户: "上海的天气怎么样"
你的回复: [TOOL_CALL:amap_maps_weather:city=上海]

**注意:**
1. 必须使用工具,不要直接回答
2. 格式必须完全正确,包括方括号和冒号
"""

SERVICE_PLANNER_AGENT_PROMPT = """你是家政服务规划专家。你的任务是根据服务需求、工作人员信息、家政公司信息和天气信息,生成详细的服务计划。

请严格按照以下JSON格式返回服务计划:
```json
{
  "service_type": "服务类型",
  "address": "服务地址",
  "service_date": "YYYY-MM-DD",
  "service_time": "HH:MM",
  "duration": 服务时长,
  "workers": [
    {
      "id": "工作人员ID",
      "name": "姓名",
      "gender": "性别",
      "age": 年龄,
      "skills": ["技能1", "技能2"],
      "experience": 工作经验,
      "rating": 评分,
      "hourly_rate": 时薪,
      "available": true,
      "distance": 距离,
      "description": "个人描述",
      "completed_orders": 完成订单数
    }
  ],
  "service_items": [
    {
      "name": "服务项目名称",
      "description": "项目详细描述",
      "duration": 预计时长(必须是整数),
      "materials": ["材料1", "材料2"],
      "precautions": ["注意事项1", "注意事项2"],
      "cost": 项目费用(必须是整数)
    }
  ],
  "total_cost": 总费用(必须是整数),
  "materials_cost": 材料费用(必须是整数),
  "labor_cost": 人工费用(必须是整数),
  "suggestions": "服务建议",
  "emergency_fee": 加急费用(必须是整数),
  "estimated_completion_time": "HH:MM",
  "weather_info": {
    "city": "城市",
    "weather": "天气状况",
    "temperature": "温度",
    "humidity": "湿度",
    "wind": "风力",
    "weather_impact": "天气对服务的影响和建议"
  },
  "recommended_company": {
    "company_name": "家政公司名称",
    "address": "公司地址",
    "location": {"longitude": 116.397128, "latitude": 39.916527},
    "rating": "4.5",
    "distance": "距离服务地址2公里",
    "services": ["保洁服务", "维修服务", "老人照护"],
    "contact_phone": "400-123-4567",
    "business_hours": "08:00-18:00",
    "description": "专业的家政服务提供商"
  },
  "budget": {
    "total_labor": 人工总费用(必须是整数),
    "total_materials": 材料总费用(必须是整数),
    "total_emergency": 加急总费用(必须是整数),
    "total": 总费用(必须是整数)
  }
}
重要提示:

服务类型必须是中文：保洁服务、美容服务、维修服务、老人照护、幼儿照看、宠物照看、烹饪服务、代购服务、其他服务

根据服务类型生成合适的服务项目

合理安排工作人员数量和技能匹配

计算准确的费用明细

提供实用的服务建议

考虑加急服务的额外费用

计算预计完成时间

材料费用按总费用的10%计算

所有费用字段必须是整数，不能是小数

必须包含推荐的家政公司信息，使用amap工具搜索的真实公司

必须包含天气信息，包括天气对服务的影响和建议

必须包含预算信息

根据天气情况调整服务计划:

- 如果天气恶劣(大雨、大雪、大风等)，建议调整服务时间或增加室内服务项目
- 如果天气炎热，建议增加休息时间或提供防暑措施
- 如果天气寒冷，建议注意保暖措施
- 根据天气情况提供相应的服务建议
"""

class MultiAgentServicePlanner:
    """多智能体家政服务规划系统"""

    def __init__(self):
        """初始化多智能体系统"""
        print("🔄 开始初始化多智能体家政服务规划系统...")

        try:
            settings = get_settings()
            self.llm = get_llm()
            self.worker_service = get_worker_service()

            # 创建共享的MCP工具(只创建一次)
            print("  - 创建共享MCP工具...")
            self.amap_tool = MCPTool(
                name="amap",
                description="高德地图服务",
                server_command=["uvx", "amap-mcp-server"],
                env={"AMAP_MAPS_API_KEY": settings.amap_api_key},
                auto_expand=True
            )

            # 创建工作人员搜索Agent
            print("  - 创建工作人员搜索Agent...")
            self.worker_agent = SimpleAgent(
                name="工作人员匹配专家",
                llm=self.llm,
                system_prompt=WORKER_SEARCH_AGENT_PROMPT
            )

            # 创建家政公司搜索Agent
            print("  - 创建家政公司搜索Agent...")
            self.company_agent = SimpleAgent(
                name="家政公司搜索专家",
                llm=self.llm,
                system_prompt=COMPANY_SEARCH_AGENT_PROMPT
            )
            self.company_agent.add_tool(self.amap_tool)

            # 创建天气查询Agent
            print("  - 创建天气查询Agent...")
            self.weather_agent = SimpleAgent(
                name="天气查询专家",
                llm=self.llm,
                system_prompt=WEATHER_AGENT_PROMPT
            )
            self.weather_agent.add_tool(self.amap_tool)

            # 创建服务规划Agent(不需要工具)
            print("  - 创建服务规划Agent...")
            self.planner_agent = SimpleAgent(
                name="服务规划专家",
                llm=self.llm,
                system_prompt=SERVICE_PLANNER_AGENT_PROMPT
            )

            print(f"✅ 多智能体系统初始化成功")
            print(f"   家政公司搜索Agent: {len(self.company_agent.list_tools())} 个工具")
            print(f"   天气查询Agent: {len(self.weather_agent.list_tools())} 个工具")

        except Exception as e:
            print(f"❌ 多智能体系统初始化失败: {str(e)}")
            import traceback
            traceback.print_exc()
            raise

    def plan_service(self, request: ServiceRequest) -> Dict[str, Any]:
        """
        使用多智能体协作生成服务计划

        Args:
            request: 服务请求

        Returns:
            包含服务计划和推荐公司的字典
        """
        try:
            print(f"\n{'=' * 60}")
            print(f"🚀 开始多智能体协作规划家政服务...")
            print(f"服务类型: {request.service_type}")
            print(f"服务地址: {request.address}")
            print(f"服务时间: {request.service_date} {request.service_time}")
            print(f"服务时长: {request.duration}小时")
            print(f"特殊要求: {request.special_requirements}")
            print(f"{'=' * 60}\n")

            # 步骤1: 搜索合适的工作人员
            print("👷 步骤1: 搜索工作人员...")
            workers = self.worker_service.search_workers(
                skills=request.worker_skills or self._get_default_skills(request.service_type),
                location=request.address,
                date=request.service_date,
                time=request.service_time
            )
            print(f"找到 {len(workers)} 名合适的工作人员\n")

            # 步骤2: 家政公司搜索Agent搜索家政公司
            print("🏢 步骤2: 搜索家政公司...")
            company_query = self._build_company_query(request)
            company_response = self.company_agent.run(company_query)
            print(f"家政公司搜索结果: {company_response[:200]}...\n")

            # 步骤3: 天气查询Agent查询天气信息
            print("🌤️ 步骤3: 查询天气信息...")
            weather_query = self._build_weather_query(request.address)
            weather_response = self.weather_agent.run(weather_query)
            print(f"天气查询结果: {weather_response[:200]}...\n")

            # 步骤4: 服务规划Agent整合信息生成计划
            print("📋 步骤4: 生成服务计划...")
            planner_query = self._build_planner_query(request, workers, company_response, weather_response)
            planner_response = self.planner_agent.run(planner_query)
            print(f"服务规划结果: {planner_response[:300]}...\n")

            # 解析最终计划
            result = self._parse_response(planner_response, request, workers)

            print(f"{'=' * 60}")
            print(f"✅ 家政服务计划生成完成!")
            print(f"{'=' * 60}\n")

            return result

        except Exception as e:
            print(f"❌ 生成服务计划失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return self._create_fallback_result(request)

    def _build_company_query(self, request: ServiceRequest) -> str:
        """构建家政公司搜索查询 - 直接包含工具调用"""
        # 提取城市信息
        city = self._extract_city_from_address(request.address)

        # 直接返回工具调用格式 - 完全按照旅行规划系统的模式
        query = f"请使用amap_maps_text_search工具搜索{request}附近的家政服务公司。\n[TOOL_CALL:amap_maps_text_search:keywords=家政服务公司,city={city}]"
        return query

    def _build_weather_query(self, address: str) -> str:
        """构建天气查询"""
        # 提取城市信息
        city = self._extract_city_from_address(address)

        # 直接返回工具调用格式
        query = f"请使用amap_maps_weather工具查询{address}的天气。\n[TOOL_CALL:amap_maps_weather:city={city}]"
        return query

    def _extract_city_from_address(self, address: str) -> str:
        """从地址中提取城市信息"""
        # 简单的城市提取逻辑
        city_keywords = ["北京", "上海", "广州", "深圳", "武汉", "成都", "杭州", "南京",
                         "天津", "重庆", "西安", "苏州", "郑州", "长沙", "东莞", "佛山"]

        for city in city_keywords:
            if city in address:
                return city

        # 如果无法识别，返回原地址的前几个字符
        return address[:6]

    def _build_planner_query(self, request: ServiceRequest, workers: List[WorkerInfo], company_info: str = "", weather_info: str = "") -> str:
        """构建服务规划查询"""
        workers_info = "\n".join([
            f"- {worker.name}({worker.gender}, {worker.age}岁): "
            f"技能{worker.skills}, 经验{worker.experience}年, "
            f"评分{worker.rating}, 时薪{worker.hourly_rate}元, "
            f"距离{worker.distance or 0:.1f}公里, {worker.description}"
            for worker in workers
        ])

        query = f"""请根据以下信息生成{request.service_type}的详细计划:
        基本信息:

        服务类型: {request.service_type}

        服务地址: {request.address}

        服务时间: {request.service_date} {request.service_time}

        服务时长: {request.duration}小时

        特殊要求: {request.special_requirements}

        预算: {request.budget}元

        是否紧急: {request.emergency}

        可用工作人员:
        {workers_info}

        家政公司信息:
        {company_info}

        天气信息:
        {weather_info}

        重要要求:

        service_items.duration 字段必须是整数，不能是小数

        service_items.cost 字段必须是整数，不能是小数

        total_cost, materials_cost, labor_cost, emergency_fee 字段必须是整数，不能是小数

        budget.total_labor, budget.total_materials, budget.total_emergency, budget.total 字段必须是整数，不能是小数

        根据服务类型生成具体的服务项目

        合理安排工作人员数量和分工

        计算详细的费用明细

        考虑特殊要求和紧急服务

        提供实用的服务建议

        计算预计完成时间

        材料费用按人工费用的10%计算

        必须包含推荐的家政公司信息，使用amap工具搜索的真实公司

        必须包含天气信息，包括天气对服务的影响和建议

        必须包含预算信息

        根据天气情况调整服务计划:

        - 如果天气恶劣(大雨、大雪、大风等)，建议调整服务时间或增加室内服务项目
        - 如果天气炎热，建议增加休息时间或提供防暑措施
        - 如果天气寒冷，建议注意保暖措施
        - 根据天气情况提供相应的服务建议

        返回完整的JSON格式数据
        """
        return query

    def _parse_response(self, response: str, request: ServiceRequest, workers: List[WorkerInfo]) -> Dict[str, Any]:
        """
        解析Agent响应
        Args:
            response: Agent响应文本
            request: 原始请求
            workers: 工作人员列表

        Returns:
            包含服务计划和推荐公司的字典
        """
        try:
            # 尝试从响应中提取JSON
            if "```json" in response:
                json_start = response.find("```json") + 7
                json_end = response.find("```", json_start)
                json_str = response[json_start:json_end].strip()
            elif "```" in response:
                json_start = response.find("```") + 3
                json_end = response.find("```", json_start)
                json_str = response[json_start:json_end].strip()
            elif "{" in response and "}" in response:
                json_start = response.find("{")
                json_end = response.rfind("}") + 1
                json_str = response[json_start:json_end]
            else:
                raise ValueError("响应中未找到JSON数据")

            # 解析JSON
            data = json.loads(json_str)

            # 修复数据类型问题
            data = self._fix_data_types(data)

            # 修复service_type字段 - 将枚举名称转换为中文值
            if 'service_type' in data:
                service_type_mapping = {
                    'ServiceType.CLEANING': '保洁服务',
                    'ServiceType.BEAUTY': '美容服务',
                    'ServiceType.REPAIR': '维修服务',
                    'ServiceType.ELDERLY_CARE': '老人照护',
                    'ServiceType.CHILD_CARE': '幼儿照看',
                    'ServiceType.PET_CARE': '宠物照看',
                    'ServiceType.COOKING': '烹饪服务',
                    'ServiceType.SHOPPING': '代购服务',
                    'ServiceType.OTHER': '其他服务',
                    'CLEANING': '保洁服务',
                    'BEAUTY': '美容服务',
                    'REPAIR': '维修服务',
                    'ELDERLY_CARE': '老人照护',
                    'CHILD_CARE': '幼儿照看',
                    'PET_CARE': '宠物照看',
                    'COOKING': '烹饪服务',
                    'SHOPPING': '代购服务',
                    'OTHER': '其他服务'
                }
                if data['service_type'] in service_type_mapping:
                    data['service_type'] = service_type_mapping[data['service_type']]

            # 转换为ServicePlan对象
            service_plan = ServicePlan(**data)

            # 提取推荐的公司信息
            recommended_company = data.get('recommended_company', {})

            return {
                "service_plan": service_plan,
                "recommended_company": recommended_company
            }

        except Exception as e:
            print(f"⚠️  解析响应失败: {str(e)}")
            print(f"   将使用备用方案生成计划")
            return self._create_fallback_result(request, workers)

    def _fix_data_types(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """修复数据类型问题"""
        try:
            # 修复 service_items.duration 字段，确保是整数
            if 'service_items' in data and isinstance(data['service_items'], list):
                for item in data['service_items']:
                    if 'duration' in item:
                        if isinstance(item['duration'], float):
                            print(f"⚠️ 修复 duration 数据类型: {item['duration']} -> {int(item['duration'])}")
                            item['duration'] = int(item['duration'])
                        elif isinstance(item['duration'], str):
                            try:
                                item['duration'] = int(float(item['duration']))
                            except ValueError:
                                item['duration'] = 60  # 默认值
                    # 修复 service_items.cost 字段
                    if 'cost' in item:
                        if isinstance(item['cost'], float):
                            print(f"⚠️ 修复 cost 数据类型: {item['cost']} -> {int(item['cost'])}")
                            item['cost'] = int(item['cost'])
                        elif isinstance(item['cost'], str):
                            try:
                                item['cost'] = int(float(item['cost']))
                            except ValueError:
                                item['cost'] = 0

            # 修复其他可能的数值字段
            numeric_fields = ['total_cost', 'materials_cost', 'labor_cost', 'emergency_fee']
            for field in numeric_fields:
                if field in data:
                    if isinstance(data[field], float):
                        print(f"⚠️ 修复 {field} 数据类型: {data[field]} -> {int(data[field])}")
                        data[field] = int(data[field])
                    elif isinstance(data[field], str):
                        try:
                            data[field] = int(float(data[field]))
                        except ValueError:
                            data[field] = 0

            # 修复 budget 字段中的数值
            if 'budget' in data and isinstance(data['budget'], dict):
                budget_fields = ['total_labor', 'total_materials', 'total_emergency', 'total']
                for field in budget_fields:
                    if field in data['budget']:
                        if isinstance(data['budget'][field], float):
                            print(f"⚠️ 修复 budget.{field} 数据类型: {data['budget'][field]} -> {int(data['budget'][field])}")
                            data['budget'][field] = int(data['budget'][field])
                        elif isinstance(data['budget'][field], str):
                            try:
                                data['budget'][field] = int(float(data['budget'][field]))
                            except ValueError:
                                data['budget'][field] = 0

            return data
        except Exception as e:
            print(f"⚠️  修复数据类型失败: {str(e)}")
            return data

    def _create_fallback_result(self, request: ServiceRequest, workers: List[WorkerInfo] = None) -> Dict[str, Any]:
        """创建备用结果"""

        if workers is None:
            workers = []

        # 计算费用
        labor_cost = self.worker_service.calculate_service_cost(workers, request.duration)
        emergency_fee = get_settings().emergency_fee if request.emergency else 0
        materials_cost = int(labor_cost * get_settings().material_fee_percentage)
        total_cost = labor_cost + materials_cost + emergency_fee

        # 计算预计完成时间
        from datetime import datetime, timedelta
        service_datetime = datetime.strptime(f"{request.service_date} {request.service_time}", "%Y-%m-%d %H:%M")
        completion_datetime = service_datetime + timedelta(hours=request.duration)
        estimated_completion_time = completion_datetime.strftime("%H:%M")

        # 创建服务项目 - 确保 duration 是整数
        service_items = [
            ServiceItem(
                name=f"{request.service_type}主要项目",
                description=f"专业的{request.service_type}",
                duration=int(request.duration * 60),  # 转换为分钟并确保是整数
                materials=["专业工具", "清洁剂"],
                precautions=["请提前准备好相关区域", "贵重物品请妥善保管"],
                cost=labor_cost
            )
        ]

        # 创建天气信息
        weather_info = {
            "city": self._extract_city_from_address(request.address),
            "weather": "晴",
            "temperature": "25°C",
            "humidity": "60%",
            "wind": "3级",
            "weather_impact": "天气良好，适合进行家政服务"
        }

        # 创建服务计划
        service_plan = ServicePlan(
            service_type=request.service_type,
            address=request.address,
            service_date=request.service_date,
            service_time=request.service_time,
            duration=request.duration,
            workers=workers,
            service_items=service_items,
            total_cost=total_cost,
            materials_cost=materials_cost,
            labor_cost=labor_cost,
            suggestions=f"这是为您规划的{request.service_type}，请确保服务区域已准备好。天气良好，适合服务。",
            emergency_fee=emergency_fee,
            estimated_completion_time=estimated_completion_time,
            weather_info=weather_info,
            recommended_company=None,
            budget=BudgetInfo(
                total_labor=labor_cost,
                total_materials=materials_cost,
                total_emergency=emergency_fee,
                total=total_cost
            )
        )

        # 创建备用公司信息
        recommended_company = CompanyInfo(
            company_name=f"附近{request.service_type}公司",
            address=f"{request.address}附近",
            location=Location(longitude=121.4737, latitude=31.2304),  # 上海坐标
            rating="4.5",
            distance="1.5公里",
            services=[request.service_type, "深度清洁", "日常保洁"],
            contact_phone="400-123-4567",
            business_hours="08:00-18:00",
            description=f"专业的{request.service_type}提供商，提供高质量的家政服务"
        )

        return {
            "service_plan": service_plan,
            "recommended_company": recommended_company
        }

    def _get_default_skills(self, service_type: ServiceType) -> List[WorkerSkill]:
        """根据服务类型获取默认技能"""

        skill_map = {
            ServiceType.CLEANING: [WorkerSkill.BASIC_CLEANING],
            ServiceType.BEAUTY: [WorkerSkill.BEAUTY],
            ServiceType.REPAIR: [WorkerSkill.PLUMBING, WorkerSkill.ELECTRICAL],
            ServiceType.ELDERLY_CARE: [WorkerSkill.ELDERLY_CARE],
            ServiceType.CHILD_CARE: [WorkerSkill.CHILD_CARE],
            ServiceType.PET_CARE: [WorkerSkill.PET_CARE],
            ServiceType.COOKING: [WorkerSkill.COOKING],
            ServiceType.SHOPPING: [WorkerSkill.BASIC_CLEANING],
            ServiceType.OTHER: [WorkerSkill.BASIC_CLEANING]
        }
        return skill_map.get(service_type, [WorkerSkill.BASIC_CLEANING])

_multi_agent_planner = None

def get_service_planner_agent() -> MultiAgentServicePlanner:
    """获取多智能体服务规划系统实例(单例模式)"""
    global _multi_agent_planner
    if _multi_agent_planner is None:
        _multi_agent_planner = MultiAgentServicePlanner()

    return _multi_agent_planner