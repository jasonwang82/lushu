"""旅游路书数据模型"""
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict
from datetime import datetime, date
import json


@dataclass
class Location:
    """地点信息"""
    name: str
    address: Optional[str] = None
    coordinates: Optional[Dict[str, float]] = None  # {"lat": xx, "lng": xx}
    description: Optional[str] = None

    def to_dict(self):
        return asdict(self)


@dataclass
class Activity:
    """活动项"""
    time: str  # 时间，如 "09:00" 或 "09:00-11:00"
    title: str
    location: Optional[Location] = None
    description: Optional[str] = None
    duration: Optional[str] = None  # 持续时间，如 "2小时"
    cost: Optional[float] = None  # 费用
    notes: Optional[str] = None  # 注意事项

    def to_dict(self):
        data = asdict(self)
        if self.location:
            data['location'] = self.location.to_dict()
        return data


@dataclass
class Transportation:
    """交通信息"""
    type: str  # 类型：飞机、火车、汽车、地铁等
    departure: Location
    arrival: Location
    departure_time: str
    arrival_time: str
    number: Optional[str] = None  # 航班号/车次
    cost: Optional[float] = None
    notes: Optional[str] = None
    booking_info: Optional[str] = None  # 预订信息

    def to_dict(self):
        data = asdict(self)
        data['departure'] = self.departure.to_dict()
        data['arrival'] = self.arrival.to_dict()
        return data


@dataclass
class Accommodation:
    """住宿信息"""
    name: str
    location: Location
    check_in: str  # 入住日期
    check_out: str  # 退房日期
    room_type: Optional[str] = None
    cost: Optional[float] = None
    booking_info: Optional[str] = None
    contact: Optional[str] = None
    notes: Optional[str] = None

    def to_dict(self):
        data = asdict(self)
        data['location'] = self.location.to_dict()
        return data


@dataclass
class DayItinerary:
    """单日行程"""
    date: str  # 日期，格式如 "2024-01-01"
    day_number: int  # 第几天
    title: str  # 当日主题
    activities: List[Activity] = field(default_factory=list)
    accommodation: Optional[Accommodation] = None
    transportation: List[Transportation] = field(default_factory=list)
    notes: Optional[str] = None

    def to_dict(self):
        data = {
            'date': self.date,
            'day_number': self.day_number,
            'title': self.title,
            'activities': [act.to_dict() for act in self.activities],
            'transportation': [trans.to_dict() for trans in self.transportation],
            'notes': self.notes
        }
        if self.accommodation:
            data['accommodation'] = self.accommodation.to_dict()
        return data


@dataclass
class Budget:
    """预算信息"""
    category: str  # 类别：交通、住宿、餐饮、门票等
    estimated: float  # 预估费用
    actual: Optional[float] = None  # 实际费用
    notes: Optional[str] = None

    def to_dict(self):
        return asdict(self)


@dataclass
class TravelItinerary:
    """完整旅游路书"""
    title: str
    destination: str
    start_date: str
    end_date: str
    travelers: List[str] = field(default_factory=list)
    days: List[DayItinerary] = field(default_factory=list)
    budget: List[Budget] = field(default_factory=list)
    emergency_contacts: Dict[str, str] = field(default_factory=dict)
    packing_list: List[str] = field(default_factory=list)
    notes: Optional[str] = None

    def to_dict(self):
        return {
            'title': self.title,
            'destination': self.destination,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'travelers': self.travelers,
            'days': [day.to_dict() for day in self.days],
            'budget': [b.to_dict() for b in self.budget],
            'emergency_contacts': self.emergency_contacts,
            'packing_list': self.packing_list,
            'notes': self.notes
        }

    def to_json(self, indent=2):
        """转换为JSON格式"""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=indent)

    @classmethod
    def from_json(cls, json_str: str):
        """从JSON字符串创建路书对象"""
        data = json.loads(json_str)
        return cls.from_dict(data)

    @classmethod
    def from_dict(cls, data: dict):
        """从字典创建路书对象"""
        # 解析每日行程
        days = []
        for day_data in data.get('days', []):
            # 解析活动
            activities = []
            for act_data in day_data.get('activities', []):
                location = None
                if act_data.get('location'):
                    location = Location(**act_data['location'])
                activities.append(Activity(
                    time=act_data['time'],
                    title=act_data['title'],
                    location=location,
                    description=act_data.get('description'),
                    duration=act_data.get('duration'),
                    cost=act_data.get('cost'),
                    notes=act_data.get('notes')
                ))

            # 解析交通
            transportation = []
            for trans_data in day_data.get('transportation', []):
                transportation.append(Transportation(
                    type=trans_data['type'],
                    departure=Location(**trans_data['departure']),
                    arrival=Location(**trans_data['arrival']),
                    departure_time=trans_data['departure_time'],
                    arrival_time=trans_data['arrival_time'],
                    number=trans_data.get('number'),
                    cost=trans_data.get('cost'),
                    notes=trans_data.get('notes'),
                    booking_info=trans_data.get('booking_info')
                ))

            # 解析住宿
            accommodation = None
            if day_data.get('accommodation'):
                acc_data = day_data['accommodation']
                accommodation = Accommodation(
                    name=acc_data['name'],
                    location=Location(**acc_data['location']),
                    check_in=acc_data['check_in'],
                    check_out=acc_data['check_out'],
                    room_type=acc_data.get('room_type'),
                    cost=acc_data.get('cost'),
                    booking_info=acc_data.get('booking_info'),
                    contact=acc_data.get('contact'),
                    notes=acc_data.get('notes')
                )

            days.append(DayItinerary(
                date=day_data['date'],
                day_number=day_data['day_number'],
                title=day_data['title'],
                activities=activities,
                accommodation=accommodation,
                transportation=transportation,
                notes=day_data.get('notes')
            ))

        # 解析预算
        budget = [Budget(**b) for b in data.get('budget', [])]

        return cls(
            title=data['title'],
            destination=data['destination'],
            start_date=data['start_date'],
            end_date=data['end_date'],
            travelers=data.get('travelers', []),
            days=days,
            budget=budget,
            emergency_contacts=data.get('emergency_contacts', {}),
            packing_list=data.get('packing_list', []),
            notes=data.get('notes')
        )

    def get_total_budget(self) -> Dict[str, float]:
        """计算总预算"""
        result = {
            'estimated_total': 0.0,
            'actual_total': 0.0,
            'by_category': {}
        }

        for item in self.budget:
            result['estimated_total'] += item.estimated
            if item.actual:
                result['actual_total'] += item.actual

            if item.category not in result['by_category']:
                result['by_category'][item.category] = {
                    'estimated': 0.0,
                    'actual': 0.0
                }
            result['by_category'][item.category]['estimated'] += item.estimated
            if item.actual:
                result['by_category'][item.category]['actual'] += item.actual

        return result
