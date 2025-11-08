"""
数据模型定义
Travel Itinerary Data Models
"""

from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict
from datetime import datetime, date, time
from enum import Enum
import json


class TransportationType(Enum):
    """交通方式"""
    FLIGHT = "flight"  # 飞机
    TRAIN = "train"  # 火车
    BUS = "bus"  # 大巴
    CAR = "car"  # 自驾
    TAXI = "taxi"  # 出租车
    SUBWAY = "subway"  # 地铁
    FERRY = "ferry"  # 轮渡
    WALKING = "walking"  # 步行
    OTHER = "other"  # 其他


class ActivityType(Enum):
    """活动类型"""
    SIGHTSEEING = "sightseeing"  # 观光
    DINING = "dining"  # 用餐
    SHOPPING = "shopping"  # 购物
    ENTERTAINMENT = "entertainment"  # 娱乐
    SPORTS = "sports"  # 运动
    CULTURAL = "cultural"  # 文化活动
    RELAXATION = "relaxation"  # 休闲
    OTHER = "other"  # 其他


@dataclass
class Place:
    """地点信息"""
    name: str  # 地点名称
    address: Optional[str] = None  # 地址
    latitude: Optional[float] = None  # 纬度
    longitude: Optional[float] = None  # 经度
    description: Optional[str] = None  # 描述
    contact: Optional[str] = None  # 联系方式
    website: Optional[str] = None  # 网站
    rating: Optional[float] = None  # 评分
    notes: Optional[str] = None  # 备注

    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)


@dataclass
class Transportation:
    """交通信息"""
    type: TransportationType  # 交通方式
    departure_place: str  # 出发地
    arrival_place: str  # 目的地
    departure_time: Optional[str] = None  # 出发时间
    arrival_time: Optional[str] = None  # 到达时间
    carrier: Optional[str] = None  # 承运商（航空公司、铁路等）
    number: Optional[str] = None  # 班次号（航班号、车次等）
    seat: Optional[str] = None  # 座位信息
    cost: Optional[float] = None  # 费用
    booking_reference: Optional[str] = None  # 预订参考号
    notes: Optional[str] = None  # 备注

    def to_dict(self) -> Dict:
        """转换为字典"""
        data = asdict(self)
        data['type'] = self.type.value
        return data


@dataclass
class Accommodation:
    """住宿信息"""
    name: str  # 酒店/住宿名称
    address: Optional[str] = None  # 地址
    check_in_date: Optional[str] = None  # 入住日期
    check_out_date: Optional[str] = None  # 离店日期
    room_type: Optional[str] = None  # 房间类型
    cost: Optional[float] = None  # 费用
    booking_reference: Optional[str] = None  # 预订参考号
    contact: Optional[str] = None  # 联系方式
    rating: Optional[float] = None  # 评分
    notes: Optional[str] = None  # 备注

    def to_dict(self) -> Dict:
        """转换为字典"""
        return asdict(self)


@dataclass
class Activity:
    """活动信息"""
    name: str  # 活动名称
    type: ActivityType  # 活动类型
    start_time: Optional[str] = None  # 开始时间
    end_time: Optional[str] = None  # 结束时间
    location: Optional[Place] = None  # 地点
    cost: Optional[float] = None  # 费用
    booking_required: bool = False  # 是否需要预订
    booking_reference: Optional[str] = None  # 预订参考号
    description: Optional[str] = None  # 描述
    notes: Optional[str] = None  # 备注

    def to_dict(self) -> Dict:
        """转换为字典"""
        data = asdict(self)
        data['type'] = self.type.value
        if self.location:
            data['location'] = self.location.to_dict()
        return data


@dataclass
class DaySchedule:
    """每日行程"""
    date: str  # 日期
    day_number: int  # 第几天
    title: Optional[str] = None  # 标题
    activities: List[Activity] = field(default_factory=list)  # 活动列表
    transportation: List[Transportation] = field(default_factory=list)  # 交通列表
    accommodation: Optional[Accommodation] = None  # 住宿
    meals: List[str] = field(default_factory=list)  # 餐饮
    budget: Optional[float] = None  # 当日预算
    actual_cost: Optional[float] = None  # 实际花费
    notes: Optional[str] = None  # 备注
    highlights: List[str] = field(default_factory=list)  # 亮点

    def add_activity(self, activity: Activity):
        """添加活动"""
        self.activities.append(activity)

    def add_transportation(self, transport: Transportation):
        """添加交通"""
        self.transportation.append(transport)

    def calculate_cost(self) -> float:
        """计算当日总费用"""
        total = 0.0
        for activity in self.activities:
            if activity.cost:
                total += activity.cost
        for transport in self.transportation:
            if transport.cost:
                total += transport.cost
        if self.accommodation and self.accommodation.cost:
            total += self.accommodation.cost
        return total

    def to_dict(self) -> Dict:
        """转换为字典"""
        return {
            'date': self.date,
            'day_number': self.day_number,
            'title': self.title,
            'activities': [a.to_dict() for a in self.activities],
            'transportation': [t.to_dict() for t in self.transportation],
            'accommodation': self.accommodation.to_dict() if self.accommodation else None,
            'meals': self.meals,
            'budget': self.budget,
            'actual_cost': self.actual_cost,
            'notes': self.notes,
            'highlights': self.highlights
        }


@dataclass
class TravelItinerary:
    """旅游路书"""
    title: str  # 标题
    destination: str  # 目的地
    start_date: str  # 开始日期
    end_date: str  # 结束日期
    travelers: List[str] = field(default_factory=list)  # 旅行者
    daily_schedules: List[DaySchedule] = field(default_factory=list)  # 每日行程
    total_budget: Optional[float] = None  # 总预算
    total_cost: Optional[float] = None  # 总费用
    currency: str = "CNY"  # 货币单位
    description: Optional[str] = None  # 描述
    emergency_contacts: List[Dict[str, str]] = field(default_factory=list)  # 紧急联系人
    important_info: List[str] = field(default_factory=list)  # 重要信息
    packing_list: List[str] = field(default_factory=list)  # 打包清单
    notes: Optional[str] = None  # 备注
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def add_day_schedule(self, schedule: DaySchedule):
        """添加每日行程"""
        self.daily_schedules.append(schedule)
        self.daily_schedules.sort(key=lambda x: x.day_number)

    def get_day_schedule(self, day_number: int) -> Optional[DaySchedule]:
        """获取指定天数的行程"""
        for schedule in self.daily_schedules:
            if schedule.day_number == day_number:
                return schedule
        return None

    def calculate_total_cost(self) -> float:
        """计算总费用"""
        total = 0.0
        for schedule in self.daily_schedules:
            total += schedule.calculate_cost()
        self.total_cost = total
        return total

    def get_duration(self) -> int:
        """获取旅行天数"""
        return len(self.daily_schedules)

    def to_dict(self) -> Dict:
        """转换为字典"""
        return {
            'title': self.title,
            'destination': self.destination,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'travelers': self.travelers,
            'daily_schedules': [d.to_dict() for d in self.daily_schedules],
            'total_budget': self.total_budget,
            'total_cost': self.total_cost,
            'currency': self.currency,
            'description': self.description,
            'emergency_contacts': self.emergency_contacts,
            'important_info': self.important_info,
            'packing_list': self.packing_list,
            'notes': self.notes,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    def to_json(self, indent: int = 2) -> str:
        """转换为JSON字符串"""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=indent)

    @classmethod
    def from_dict(cls, data: Dict) -> 'TravelItinerary':
        """从字典创建"""
        # 处理每日行程
        daily_schedules = []
        for day_data in data.get('daily_schedules', []):
            # 处理活动
            activities = []
            for act_data in day_data.get('activities', []):
                location = None
                if act_data.get('location'):
                    location = Place(**act_data['location'])
                activity = Activity(
                    name=act_data['name'],
                    type=ActivityType(act_data['type']),
                    start_time=act_data.get('start_time'),
                    end_time=act_data.get('end_time'),
                    location=location,
                    cost=act_data.get('cost'),
                    booking_required=act_data.get('booking_required', False),
                    booking_reference=act_data.get('booking_reference'),
                    description=act_data.get('description'),
                    notes=act_data.get('notes')
                )
                activities.append(activity)

            # 处理交通
            transportation = []
            for trans_data in day_data.get('transportation', []):
                transport = Transportation(
                    type=TransportationType(trans_data['type']),
                    departure_place=trans_data['departure_place'],
                    arrival_place=trans_data['arrival_place'],
                    departure_time=trans_data.get('departure_time'),
                    arrival_time=trans_data.get('arrival_time'),
                    carrier=trans_data.get('carrier'),
                    number=trans_data.get('number'),
                    seat=trans_data.get('seat'),
                    cost=trans_data.get('cost'),
                    booking_reference=trans_data.get('booking_reference'),
                    notes=trans_data.get('notes')
                )
                transportation.append(transport)

            # 处理住宿
            accommodation = None
            if day_data.get('accommodation'):
                accommodation = Accommodation(**day_data['accommodation'])

            # 创建每日行程
            day_schedule = DaySchedule(
                date=day_data['date'],
                day_number=day_data['day_number'],
                title=day_data.get('title'),
                activities=activities,
                transportation=transportation,
                accommodation=accommodation,
                meals=day_data.get('meals', []),
                budget=day_data.get('budget'),
                actual_cost=day_data.get('actual_cost'),
                notes=day_data.get('notes'),
                highlights=day_data.get('highlights', [])
            )
            daily_schedules.append(day_schedule)

        # 创建旅游路书
        return cls(
            title=data['title'],
            destination=data['destination'],
            start_date=data['start_date'],
            end_date=data['end_date'],
            travelers=data.get('travelers', []),
            daily_schedules=daily_schedules,
            total_budget=data.get('total_budget'),
            total_cost=data.get('total_cost'),
            currency=data.get('currency', 'CNY'),
            description=data.get('description'),
            emergency_contacts=data.get('emergency_contacts', []),
            important_info=data.get('important_info', []),
            packing_list=data.get('packing_list', []),
            notes=data.get('notes'),
            created_at=data.get('created_at', datetime.now().isoformat()),
            updated_at=data.get('updated_at', datetime.now().isoformat())
        )

    @classmethod
    def from_json(cls, json_str: str) -> 'TravelItinerary':
        """从JSON字符串创建"""
        data = json.loads(json_str)
        return cls.from_dict(data)
