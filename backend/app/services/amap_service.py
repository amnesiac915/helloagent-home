"""高德地图MCP服务封装"""

from typing import List, Dict, Any, Optional
from hello_agents.tools import MCPTool
from ..config import get_settings
from ..models.schemas import Location

# 全局MCP工具实例
_amap_mcp_tool = None


def get_amap_mcp_tool() -> MCPTool:
    """
    获取高德地图MCP工具实例(单例模式)

    Returns:
        MCPTool实例
    """
    global _amap_mcp_tool

    if _amap_mcp_tool is None:
        settings = get_settings()

        if not settings.amap_api_key:
            raise ValueError("高德地图API Key未配置,请在.env文件中设置AMAP_API_KEY")

        # 创建MCP工具
        _amap_mcp_tool = MCPTool(
            name="amap",
            description="高德地图服务,支持地址解析、路径规划等功能",
            server_command=["uvx", "amap-mcp-server"],
            env={"AMAP_MAPS_API_KEY": settings.amap_api_key},
            auto_expand=True
        )

        print(f"✅ 高德地图MCP工具初始化成功")
        print(f"   工具数量: {len(_amap_mcp_tool._available_tools)}")

        # 打印可用工具列表
        if _amap_mcp_tool._available_tools:
            print("   可用工具:")
            for tool in _amap_mcp_tool._available_tools[:5]:
                print(f"     - {tool.get('name', 'unknown')}")
            if len(_amap_mcp_tool._available_tools) > 5:
                print(f"     ... 还有 {len(_amap_mcp_tool._available_tools) - 5} 个工具")

    return _amap_mcp_tool


class AmapService:
    """高德地图服务封装类"""

    def __init__(self):
        """初始化服务"""
        self.mcp_tool = get_amap_mcp_tool()

    def geocode(self, address: str, city: Optional[str] = None) -> Optional[Location]:
        """
        地理编码(地址转坐标)

        Args:
            address: 地址
            city: 城市

        Returns:
            经纬度坐标
        """
        try:
            arguments = {"address": address}
            if city:
                arguments["city"] = city

            result = self.mcp_tool.run({
                "action": "call_tool",
                "tool_name": "maps_geo",
                "arguments": arguments
            })

            print(f"地理编码结果: {result[:200]}...")

            # 这里返回模拟数据，实际应该解析result获取坐标
            return Location(longitude=116.397128, latitude=39.916527)

        except Exception as e:
            print(f"❌ 地理编码失败: {str(e)}")
            return None

    def calculate_distance(self, origin: Location, destination: Location) -> float:
        """
        计算两点间距离

        Args:
            origin: 起点坐标
            destination: 终点坐标

        Returns:
            距离(公里)
        """
        try:
            # 获取可用工具列表
            available_tools = self.mcp_tool._available_tools
            tool_names = [tool.get('name') for tool in available_tools]
            print(f"可用工具: {tool_names}")

            # 尝试不同的距离计算工具
            if 'maps_distance' in tool_names:
                result = self.mcp_tool.run({
                    "action": "call_tool",
                    "tool_name": "maps_distance",
                    "arguments": {
                        "origins": f"{origin.longitude},{origin.latitude}",
                        "destination": f"{destination.longitude},{destination.latitude}"
                    }
                })
            elif 'maps_route' in tool_names:
                result = self.mcp_tool.run({
                    "action": "call_tool",
                    "tool_name": "maps_route",
                    "arguments": {
                        "origin": f"{origin.longitude},{origin.latitude}",
                        "destination": f"{destination.longitude},{destination.latitude}"
                    }
                })
            elif 'maps_direction_walking' in tool_names:
                result = self.mcp_tool.run({
                    "action": "call_tool",
                    "tool_name": "maps_direction_walking",
                    "arguments": {
                        "origin": f"{origin.longitude},{origin.latitude}",
                        "destination": f"{destination.longitude},{destination.latitude}"
                    }
                })
            else:
                # 如果没有距离计算工具，使用近似计算
                print("⚠️  未找到距离计算工具，使用近似距离计算")
                return self._calculate_approx_distance(origin, destination)

            print(f"距离计算结果: {result[:200]}...")

            # TODO: 解析实际的距离数据
            # 这里返回模拟距离
            return 5.2  # 公里

        except Exception as e:
            print(f"❌ 距离计算失败: {str(e)}")
            # 计算大致距离
            return self._calculate_approx_distance(origin, destination)

    def _calculate_approx_distance(self, origin: Location, destination: Location) -> float:
        """计算大致距离(简化版)"""
        import math
        # 简化版距离计算
        dx = destination.longitude - origin.longitude
        dy = destination.latitude - origin.latitude
        return math.sqrt(dx*dx + dy*dy) * 111  # 大致转换为公里


# 全局服务实例
_amap_service = None


def get_amap_service() -> AmapService:
    """获取高德地图服务实例(单例模式)"""
    global _amap_service

    if _amap_service is None:
        _amap_service = AmapService()

    return _amap_service