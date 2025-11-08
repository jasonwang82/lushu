"""
路书管理器
Itinerary Manager for CRUD operations
"""

import json
import os
from pathlib import Path
from typing import List, Optional, Dict
from datetime import datetime

from .models import TravelItinerary


class ItineraryManager:
    """旅游路书管理器"""

    def __init__(self, storage_dir: str = "./itineraries"):
        """
        初始化管理器

        Args:
            storage_dir: 存储路书的目录路径
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def create_itinerary(self, itinerary: TravelItinerary) -> str:
        """
        创建新的路书

        Args:
            itinerary: 旅游路书对象

        Returns:
            保存的文件路径
        """
        filename = self._generate_filename(itinerary)
        filepath = self.storage_dir / filename
        self.save_itinerary(itinerary, str(filepath))
        return str(filepath)

    def save_itinerary(self, itinerary: TravelItinerary, filepath: str):
        """
        保存路书到文件

        Args:
            itinerary: 旅游路书对象
            filepath: 文件路径
        """
        itinerary.updated_at = datetime.now().isoformat()
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(itinerary.to_json())

    def load_itinerary(self, filepath: str) -> TravelItinerary:
        """
        从文件加载路书

        Args:
            filepath: 文件路径

        Returns:
            旅游路书对象
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            json_str = f.read()
        return TravelItinerary.from_json(json_str)

    def list_itineraries(self) -> List[Dict[str, str]]:
        """
        列出所有路书

        Returns:
            路书列表，包含文件名和标题
        """
        itineraries = []
        for file_path in self.storage_dir.glob("*.json"):
            try:
                itinerary = self.load_itinerary(str(file_path))
                itineraries.append({
                    'filename': file_path.name,
                    'filepath': str(file_path),
                    'title': itinerary.title,
                    'destination': itinerary.destination,
                    'start_date': itinerary.start_date,
                    'end_date': itinerary.end_date,
                    'created_at': itinerary.created_at
                })
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
                continue

        # 按创建时间排序
        itineraries.sort(key=lambda x: x['created_at'], reverse=True)
        return itineraries

    def delete_itinerary(self, filepath: str):
        """
        删除路书文件

        Args:
            filepath: 文件路径
        """
        if os.path.exists(filepath):
            os.remove(filepath)

    def search_itineraries(self, keyword: str) -> List[Dict[str, str]]:
        """
        搜索路书

        Args:
            keyword: 搜索关键词

        Returns:
            匹配的路书列表
        """
        all_itineraries = self.list_itineraries()
        results = []

        keyword_lower = keyword.lower()
        for item in all_itineraries:
            if (keyword_lower in item['title'].lower() or
                keyword_lower in item['destination'].lower()):
                results.append(item)

        return results

    def export_to_markdown(self, itinerary: TravelItinerary, filepath: str):
        """
        导出路书为Markdown格式

        Args:
            itinerary: 旅游路书对象
            filepath: 输出文件路径
        """
        md_content = self._generate_markdown(itinerary)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)

    def _generate_filename(self, itinerary: TravelItinerary) -> str:
        """
        生成文件名

        Args:
            itinerary: 旅游路书对象

        Returns:
            文件名
        """
        # 使用目的地和开始日期生成文件名
        destination = itinerary.destination.replace(' ', '_')
        start_date = itinerary.start_date.replace('-', '')
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        return f"{destination}_{start_date}_{timestamp}.json"

    def _generate_markdown(self, itinerary: TravelItinerary) -> str:
        """
        生成Markdown格式的路书

        Args:
            itinerary: 旅游路书对象

        Returns:
            Markdown字符串
        """
        md = []

        # 标题和基本信息
        md.append(f"# {itinerary.title}\n")
        md.append(f"**目的地**: {itinerary.destination}\n")
        md.append(f"**日期**: {itinerary.start_date} ~ {itinerary.end_date}\n")
        md.append(f"**时长**: {itinerary.get_duration()} 天\n")

        if itinerary.travelers:
            md.append(f"**旅行者**: {', '.join(itinerary.travelers)}\n")

        if itinerary.total_budget:
            md.append(f"**预算**: {itinerary.total_budget} {itinerary.currency}\n")

        if itinerary.description:
            md.append(f"\n## 简介\n\n{itinerary.description}\n")

        # 重要信息
        if itinerary.important_info:
            md.append("\n## 重要信息\n\n")
            for info in itinerary.important_info:
                md.append(f"- {info}\n")

        # 紧急联系人
        if itinerary.emergency_contacts:
            md.append("\n## 紧急联系人\n\n")
            for contact in itinerary.emergency_contacts:
                md.append(f"- **{contact.get('name', 'N/A')}**: {contact.get('phone', 'N/A')}\n")

        # 打包清单
        if itinerary.packing_list:
            md.append("\n## 打包清单\n\n")
            for item in itinerary.packing_list:
                md.append(f"- [ ] {item}\n")

        # 每日行程
        md.append("\n## 详细行程\n")

        for day_schedule in itinerary.daily_schedules:
            md.append(f"\n### 第 {day_schedule.day_number} 天 - {day_schedule.date}")
            if day_schedule.title:
                md.append(f" - {day_schedule.title}")
            md.append("\n\n")

            # 亮点
            if day_schedule.highlights:
                md.append("**今日亮点**: ")
                md.append(", ".join(day_schedule.highlights))
                md.append("\n\n")

            # 交通
            if day_schedule.transportation:
                md.append("#### 交通\n\n")
                for transport in day_schedule.transportation:
                    md.append(f"- **{transport.type.value}**: {transport.departure_place} → {transport.arrival_place}")
                    if transport.departure_time and transport.arrival_time:
                        md.append(f" ({transport.departure_time} - {transport.arrival_time})")
                    if transport.carrier and transport.number:
                        md.append(f"\n  - {transport.carrier} {transport.number}")
                    if transport.cost:
                        md.append(f"\n  - 费用: {transport.cost} {itinerary.currency}")
                    md.append("\n")

            # 活动
            if day_schedule.activities:
                md.append("\n#### 活动安排\n\n")
                for activity in day_schedule.activities:
                    md.append(f"- **{activity.name}** ({activity.type.value})")
                    if activity.start_time:
                        md.append(f"\n  - 时间: {activity.start_time}")
                        if activity.end_time:
                            md.append(f" - {activity.end_time}")
                    if activity.location:
                        md.append(f"\n  - 地点: {activity.location.name}")
                        if activity.location.address:
                            md.append(f" ({activity.location.address})")
                    if activity.description:
                        md.append(f"\n  - 描述: {activity.description}")
                    if activity.cost:
                        md.append(f"\n  - 费用: {activity.cost} {itinerary.currency}")
                    if activity.booking_required:
                        md.append(f"\n  - 需要预订")
                        if activity.booking_reference:
                            md.append(f" (预订号: {activity.booking_reference})")
                    md.append("\n")

            # 餐饮
            if day_schedule.meals:
                md.append("\n#### 餐饮\n\n")
                for meal in day_schedule.meals:
                    md.append(f"- {meal}\n")

            # 住宿
            if day_schedule.accommodation:
                acc = day_schedule.accommodation
                md.append("\n#### 住宿\n\n")
                md.append(f"- **{acc.name}**")
                if acc.address:
                    md.append(f"\n  - 地址: {acc.address}")
                if acc.room_type:
                    md.append(f"\n  - 房型: {acc.room_type}")
                if acc.cost:
                    md.append(f"\n  - 费用: {acc.cost} {itinerary.currency}")
                if acc.booking_reference:
                    md.append(f"\n  - 预订号: {acc.booking_reference}")
                md.append("\n")

            # 预算
            if day_schedule.budget:
                md.append(f"\n**当日预算**: {day_schedule.budget} {itinerary.currency}\n")

            # 备注
            if day_schedule.notes:
                md.append(f"\n**备注**: {day_schedule.notes}\n")

        # 费用总结
        total_cost = itinerary.calculate_total_cost()
        md.append(f"\n## 费用总结\n\n")
        md.append(f"**预计总费用**: {total_cost:.2f} {itinerary.currency}\n")
        if itinerary.total_budget:
            remaining = itinerary.total_budget - total_cost
            md.append(f"**预算剩余**: {remaining:.2f} {itinerary.currency}\n")

        # 备注
        if itinerary.notes:
            md.append(f"\n## 备注\n\n{itinerary.notes}\n")

        md.append(f"\n---\n\n*创建时间: {itinerary.created_at}*\n")
        md.append(f"*更新时间: {itinerary.updated_at}*\n")

        return ''.join(md)

    def get_statistics(self, itinerary: TravelItinerary) -> Dict:
        """
        获取路书统计信息

        Args:
            itinerary: 旅游路书对象

        Returns:
            统计信息字典
        """
        total_activities = sum(len(day.activities) for day in itinerary.daily_schedules)
        total_transport = sum(len(day.transportation) for day in itinerary.daily_schedules)

        activity_types = {}
        transport_types = {}

        for day in itinerary.daily_schedules:
            for activity in day.activities:
                activity_type = activity.type.value
                activity_types[activity_type] = activity_types.get(activity_type, 0) + 1

            for transport in day.transportation:
                transport_type = transport.type.value
                transport_types[transport_type] = transport_types.get(transport_type, 0) + 1

        return {
            'duration': itinerary.get_duration(),
            'total_activities': total_activities,
            'total_transportation': total_transport,
            'activity_types': activity_types,
            'transport_types': transport_types,
            'total_cost': itinerary.calculate_total_cost(),
            'budget': itinerary.total_budget,
            'currency': itinerary.currency
        }
