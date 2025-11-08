"""
创建旅游路书示例
Example: Creating a Travel Itinerary
"""

import sys
from pathlib import Path

# 添加src目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from lushu import (
    TravelItinerary, DaySchedule, Place, Activity,
    Transportation, Accommodation,
    ActivityType, TransportationType,
    ItineraryManager
)


def create_example_itinerary():
    """创建一个示例旅游路书：北京3日游"""

    # 创建旅游路书主体
    itinerary = TravelItinerary(
        title="北京经典3日游",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-03",
        travelers=["张三", "李四"],
        total_budget=5000.0,
        currency="CNY",
        description="探索中国首都的历史文化与现代魅力，游览故宫、长城等经典景点。",
        emergency_contacts=[
            {"name": "紧急联系人", "phone": "138-0000-0000"},
            {"name": "酒店前台", "phone": "010-12345678"}
        ],
        important_info=[
            "携带身份证",
            "提前预约故宫门票",
            "长城建议穿运动鞋",
            "注意防晒"
        ],
        packing_list=[
            "身份证",
            "手机充电器",
            "运动鞋",
            "防晒霜",
            "相机",
            "雨伞"
        ]
    )

    # 第一天：抵达北京 + 天安门广场 + 故宫
    day1 = DaySchedule(
        date="2024-10-01",
        day_number=1,
        title="抵达北京，游览天安门和故宫",
        highlights=["天安门广场", "故宫博物院", "景山公园日落"]
    )

    # 第一天交通：飞往北京
    day1.add_transportation(Transportation(
        type=TransportationType.FLIGHT,
        departure_place="上海浦东国际机场",
        arrival_place="北京首都国际机场",
        departure_time="08:00",
        arrival_time="10:30",
        carrier="中国东方航空",
        number="MU5101",
        seat="经济舱 32A",
        cost=800.0,
        booking_reference="ABCD123"
    ))

    # 第一天交通：机场到酒店
    day1.add_transportation(Transportation(
        type=TransportationType.SUBWAY,
        departure_place="首都机场T2航站楼",
        arrival_place="王府井站",
        departure_time="11:00",
        arrival_time="12:00",
        cost=25.0
    ))

    # 第一天活动：天安门广场
    day1.add_activity(Activity(
        name="天安门广场",
        type=ActivityType.SIGHTSEEING,
        start_time="14:00",
        end_time="15:00",
        location=Place(
            name="天安门广场",
            address="北京市东城区天安门广场",
            latitude=39.9042,
            longitude=116.3976,
            description="世界最大的城市广场之一",
            rating=4.8
        ),
        cost=0.0,
        description="参观天安门广场，拍照留念"
    ))

    # 第一天活动：故宫
    day1.add_activity(Activity(
        name="故宫博物院",
        type=ActivityType.CULTURAL,
        start_time="15:30",
        end_time="18:00",
        location=Place(
            name="故宫博物院",
            address="北京市东城区景山前街4号",
            latitude=39.9163,
            longitude=116.3972,
            description="明清两代的皇家宫殿",
            rating=4.9,
            website="https://www.dpm.org.cn"
        ),
        cost=60.0,
        booking_required=True,
        booking_reference="GG20241001001",
        description="游览紫禁城，欣赏古代皇家建筑"
    ))

    # 第一天活动：景山公园
    day1.add_activity(Activity(
        name="景山公园看日落",
        type=ActivityType.SIGHTSEEING,
        start_time="18:30",
        end_time="19:30",
        location=Place(
            name="景山公园",
            address="北京市西城区景山西街44号",
            description="俯瞰故宫全景的最佳位置",
            rating=4.7
        ),
        cost=2.0,
        description="登顶景山，俯瞰故宫，观赏日落"
    ))

    # 第一天餐饮
    day1.meals = [
        "午餐：王府井小吃街（预算100元/人）",
        "晚餐：全聚德烤鸭（预订18:00，预算200元/人）"
    ]

    # 第一天住宿
    day1.accommodation = Accommodation(
        name="北京王府井希尔顿酒店",
        address="北京市东城区王府井大街8号",
        check_in_date="2024-10-01",
        check_out_date="2024-10-03",
        room_type="高级双床房",
        cost=800.0,
        booking_reference="HIL123456",
        contact="010-58128888",
        rating=4.6
    )

    day1.budget = 1500.0
    day1.notes = "提前网上预约故宫门票，避开高峰期"

    itinerary.add_day_schedule(day1)

    # 第二天：长城一日游
    day2 = DaySchedule(
        date="2024-10-02",
        day_number=2,
        title="八达岭长城一日游",
        highlights=["登长城", "长城美景", "明十三陵"]
    )

    # 第二天交通：前往长城
    day2.add_transportation(Transportation(
        type=TransportationType.BUS,
        departure_place="德胜门",
        arrival_place="八达岭长城",
        departure_time="07:00",
        arrival_time="09:00",
        carrier="877路公交",
        cost=12.0
    ))

    # 第二天活动：八达岭长城
    day2.add_activity(Activity(
        name="八达岭长城",
        type=ActivityType.SIGHTSEEING,
        start_time="09:30",
        end_time="14:00",
        location=Place(
            name="八达岭长城",
            address="北京市延庆区八达岭镇",
            latitude=40.3577,
            longitude=116.0086,
            description="万里长城最著名的一段",
            rating=4.8
        ),
        cost=40.0,
        description="登长城，体验'不到长城非好汉'的豪情"
    ))

    # 第二天活动：明十三陵
    day2.add_activity(Activity(
        name="明十三陵",
        type=ActivityType.CULTURAL,
        start_time="15:00",
        end_time="17:00",
        location=Place(
            name="明十三陵",
            address="北京市昌平区十三陵镇",
            description="明朝皇帝陵墓群",
            rating=4.5
        ),
        cost=45.0,
        description="参观定陵，了解明代皇家陵寝文化"
    ))

    # 第二天交通：返回市区
    day2.add_transportation(Transportation(
        type=TransportationType.BUS,
        departure_place="八达岭长城",
        arrival_place="德胜门",
        departure_time="17:30",
        arrival_time="19:30",
        cost=12.0
    ))

    day2.meals = [
        "午餐：长城景区餐厅（预算80元/人）",
        "晚餐：簋街小龙虾（预算150元/人）"
    ]

    day2.accommodation = day1.accommodation  # 同一酒店
    day2.budget = 800.0
    day2.notes = "长城爬坡较多，建议穿运动鞋，携带水和零食"

    itinerary.add_day_schedule(day2)

    # 第三天：颐和园 + 返程
    day3 = DaySchedule(
        date="2024-10-03",
        day_number=3,
        title="颐和园游览，返程",
        highlights=["颐和园", "昆明湖", "返回上海"]
    )

    # 第三天交通：前往颐和园
    day3.add_transportation(Transportation(
        type=TransportationType.SUBWAY,
        departure_place="王府井",
        arrival_place="北宫门",
        departure_time="08:00",
        arrival_time="09:00",
        cost=5.0
    ))

    # 第三天活动：颐和园
    day3.add_activity(Activity(
        name="颐和园",
        type=ActivityType.SIGHTSEEING,
        start_time="09:30",
        end_time="13:00",
        location=Place(
            name="颐和园",
            address="北京市海淀区新建宫门路19号",
            latitude=39.9991,
            longitude=116.2754,
            description="中国现存最大的皇家园林",
            rating=4.8,
            website="https://www.summerpalace-china.com"
        ),
        cost=30.0,
        description="游览皇家园林，乘船游昆明湖"
    ))

    # 第三天交通：前往机场
    day3.add_transportation(Transportation(
        type=TransportationType.TAXI,
        departure_place="酒店",
        arrival_place="首都国际机场",
        departure_time="14:00",
        arrival_time="15:00",
        cost=120.0
    ))

    # 第三天交通：返程航班
    day3.add_transportation(Transportation(
        type=TransportationType.FLIGHT,
        departure_place="北京首都国际机场",
        arrival_place="上海浦东国际机场",
        departure_time="17:00",
        arrival_time="19:30",
        carrier="中国东方航空",
        number="MU5102",
        seat="经济舱 28F",
        cost=850.0,
        booking_reference="EFGH456"
    ))

    day3.meals = [
        "午餐：颐和园附近餐厅（预算100元/人）"
    ]

    day3.budget = 500.0
    day3.notes = "提前3小时到达机场，办理退房手续"

    itinerary.add_day_schedule(day3)

    return itinerary


def main():
    """主函数"""
    # 创建示例路书
    print("正在创建示例旅游路书...")
    itinerary = create_example_itinerary()

    # 初始化管理器
    manager = ItineraryManager("./itineraries")

    # 保存路书
    filepath = manager.create_itinerary(itinerary)
    print(f"✓ 路书已保存到: {filepath}")

    # 计算并显示总费用
    total_cost = itinerary.calculate_total_cost()
    print(f"✓ 预计总费用: {total_cost:.2f} {itinerary.currency}")
    print(f"✓ 预算: {itinerary.total_budget} {itinerary.currency}")
    print(f"✓ 预算剩余: {itinerary.total_budget - total_cost:.2f} {itinerary.currency}")

    # 导出为Markdown
    md_filepath = "./examples/beijing_3day_trip.md"
    manager.export_to_markdown(itinerary, md_filepath)
    print(f"✓ Markdown文档已导出到: {md_filepath}")

    # 显示统计信息
    stats = manager.get_statistics(itinerary)
    print(f"\n统计信息:")
    print(f"  - 旅行天数: {stats['duration']} 天")
    print(f"  - 活动总数: {stats['total_activities']} 个")
    print(f"  - 交通次数: {stats['total_transportation']} 次")

    print("\n✓ 示例路书创建完成！")


if __name__ == "__main__":
    main()
