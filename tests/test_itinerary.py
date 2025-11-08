"""
单元测试
Unit tests for Lushu
"""

import sys
from pathlib import Path
import tempfile
import shutil
import json

# 添加src目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from lushu import (
    TravelItinerary, DaySchedule, Place, Activity,
    Transportation, Accommodation,
    ActivityType, TransportationType,
    ItineraryManager
)


def test_place_creation():
    """测试地点创建"""
    place = Place(
        name="故宫",
        address="北京市东城区景山前街4号",
        latitude=39.9163,
        longitude=116.3972
    )
    assert place.name == "故宫"
    assert place.latitude == 39.9163


def test_activity_creation():
    """测试活动创建"""
    activity = Activity(
        name="参观故宫",
        type=ActivityType.CULTURAL,
        cost=60.0
    )
    assert activity.name == "参观故宫"
    assert activity.type == ActivityType.CULTURAL
    assert activity.cost == 60.0


def test_transportation_creation():
    """测试交通创建"""
    transport = Transportation(
        type=TransportationType.FLIGHT,
        departure_place="上海",
        arrival_place="北京",
        cost=800.0
    )
    assert transport.type == TransportationType.FLIGHT
    assert transport.cost == 800.0


def test_day_schedule_creation():
    """测试每日行程创建"""
    day = DaySchedule(
        date="2024-10-01",
        day_number=1,
        title="第一天"
    )

    # 添加活动
    activity = Activity(
        name="故宫",
        type=ActivityType.CULTURAL,
        cost=60.0
    )
    day.add_activity(activity)

    # 添加交通
    transport = Transportation(
        type=TransportationType.SUBWAY,
        departure_place="酒店",
        arrival_place="故宫",
        cost=5.0
    )
    day.add_transportation(transport)

    assert len(day.activities) == 1
    assert len(day.transportation) == 1
    assert day.calculate_cost() == 65.0


def test_itinerary_creation():
    """测试路书创建"""
    itinerary = TravelItinerary(
        title="测试旅行",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-03",
        total_budget=5000.0
    )

    assert itinerary.title == "测试旅行"
    assert itinerary.destination == "北京"
    assert itinerary.total_budget == 5000.0


def test_itinerary_add_day():
    """测试添加每日行程"""
    itinerary = TravelItinerary(
        title="测试",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-03"
    )

    day1 = DaySchedule(date="2024-10-01", day_number=1)
    day2 = DaySchedule(date="2024-10-02", day_number=2)

    itinerary.add_day_schedule(day1)
    itinerary.add_day_schedule(day2)

    assert itinerary.get_duration() == 2
    assert itinerary.get_day_schedule(1) == day1


def test_cost_calculation():
    """测试费用计算"""
    itinerary = TravelItinerary(
        title="测试",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-02"
    )

    day1 = DaySchedule(date="2024-10-01", day_number=1)

    # 添加活动
    day1.add_activity(Activity(
        name="活动1",
        type=ActivityType.SIGHTSEEING,
        cost=100.0
    ))

    # 添加交通
    day1.add_transportation(Transportation(
        type=TransportationType.TAXI,
        departure_place="A",
        arrival_place="B",
        cost=50.0
    ))

    # 添加住宿
    day1.accommodation = Accommodation(
        name="酒店",
        cost=300.0
    )

    itinerary.add_day_schedule(day1)

    total = itinerary.calculate_total_cost()
    assert total == 450.0


def test_json_serialization():
    """测试JSON序列化"""
    itinerary = TravelItinerary(
        title="测试",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-02"
    )

    day1 = DaySchedule(date="2024-10-01", day_number=1)
    day1.add_activity(Activity(
        name="故宫",
        type=ActivityType.CULTURAL,
        cost=60.0
    ))

    itinerary.add_day_schedule(day1)

    # 转换为JSON
    json_str = itinerary.to_json()
    assert isinstance(json_str, str)
    assert "测试" in json_str

    # 从JSON加载
    loaded = TravelItinerary.from_json(json_str)
    assert loaded.title == itinerary.title
    assert loaded.destination == itinerary.destination
    assert len(loaded.daily_schedules) == 1


def test_manager_save_load():
    """测试管理器的保存和加载"""
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()

    try:
        manager = ItineraryManager(temp_dir)

        # 创建路书
        itinerary = TravelItinerary(
            title="测试路书",
            destination="北京",
            start_date="2024-10-01",
            end_date="2024-10-02"
        )

        # 保存
        filepath = manager.create_itinerary(itinerary)
        assert Path(filepath).exists()

        # 加载
        loaded = manager.load_itinerary(filepath)
        assert loaded.title == "测试路书"
        assert loaded.destination == "北京"

    finally:
        # 清理临时目录
        shutil.rmtree(temp_dir)


def test_manager_list():
    """测试列出路书"""
    temp_dir = tempfile.mkdtemp()

    try:
        manager = ItineraryManager(temp_dir)

        # 创建多个路书
        for i in range(3):
            itinerary = TravelItinerary(
                title=f"路书{i}",
                destination=f"城市{i}",
                start_date="2024-10-01",
                end_date="2024-10-02"
            )
            manager.create_itinerary(itinerary)

        # 列出路书
        itineraries = manager.list_itineraries()
        assert len(itineraries) == 3

    finally:
        shutil.rmtree(temp_dir)


def test_manager_search():
    """测试搜索路书"""
    temp_dir = tempfile.mkdtemp()

    try:
        manager = ItineraryManager(temp_dir)

        # 创建路书
        itinerary1 = TravelItinerary(
            title="北京之旅",
            destination="北京",
            start_date="2024-10-01",
            end_date="2024-10-02"
        )
        manager.create_itinerary(itinerary1)

        itinerary2 = TravelItinerary(
            title="上海游记",
            destination="上海",
            start_date="2024-10-01",
            end_date="2024-10-02"
        )
        manager.create_itinerary(itinerary2)

        # 搜索
        results = manager.search_itineraries("北京")
        assert len(results) == 1
        assert results[0]['title'] == "北京之旅"

    finally:
        shutil.rmtree(temp_dir)


def test_markdown_export():
    """测试Markdown导出"""
    temp_dir = tempfile.mkdtemp()

    try:
        manager = ItineraryManager(temp_dir)

        # 创建路书
        itinerary = TravelItinerary(
            title="测试路书",
            destination="北京",
            start_date="2024-10-01",
            end_date="2024-10-02"
        )

        day1 = DaySchedule(date="2024-10-01", day_number=1, title="第一天")
        day1.add_activity(Activity(
            name="故宫",
            type=ActivityType.CULTURAL,
            cost=60.0
        ))
        itinerary.add_day_schedule(day1)

        # 导出为Markdown
        md_path = Path(temp_dir) / "test.md"
        manager.export_to_markdown(itinerary, str(md_path))

        assert md_path.exists()

        # 检查内容
        content = md_path.read_text(encoding='utf-8')
        assert "测试路书" in content
        assert "北京" in content
        assert "故宫" in content

    finally:
        shutil.rmtree(temp_dir)


def test_statistics():
    """测试统计功能"""
    manager = ItineraryManager()

    itinerary = TravelItinerary(
        title="测试",
        destination="北京",
        start_date="2024-10-01",
        end_date="2024-10-03",
        total_budget=5000.0
    )

    # 第一天
    day1 = DaySchedule(date="2024-10-01", day_number=1)
    day1.add_activity(Activity(name="活动1", type=ActivityType.SIGHTSEEING, cost=100))
    day1.add_activity(Activity(name="活动2", type=ActivityType.DINING, cost=50))
    day1.add_transportation(Transportation(
        type=TransportationType.FLIGHT,
        departure_place="A",
        arrival_place="B",
        cost=800
    ))

    # 第二天
    day2 = DaySchedule(date="2024-10-02", day_number=2)
    day2.add_activity(Activity(name="活动3", type=ActivityType.SIGHTSEEING, cost=80))

    itinerary.add_day_schedule(day1)
    itinerary.add_day_schedule(day2)

    stats = manager.get_statistics(itinerary)

    assert stats['duration'] == 2
    assert stats['total_activities'] == 3
    assert stats['total_transportation'] == 1
    assert stats['activity_types']['sightseeing'] == 2
    assert stats['activity_types']['dining'] == 1
    assert stats['transport_types']['flight'] == 1
    assert stats['total_cost'] == 1030.0


def run_all_tests():
    """运行所有测试"""
    test_functions = [
        test_place_creation,
        test_activity_creation,
        test_transportation_creation,
        test_day_schedule_creation,
        test_itinerary_creation,
        test_itinerary_add_day,
        test_cost_calculation,
        test_json_serialization,
        test_manager_save_load,
        test_manager_list,
        test_manager_search,
        test_markdown_export,
        test_statistics
    ]

    passed = 0
    failed = 0

    for test_func in test_functions:
        try:
            test_func()
            print(f"✓ {test_func.__name__}")
            passed += 1
        except Exception as e:
            print(f"✗ {test_func.__name__}: {e}")
            failed += 1

    print(f"\n总计: {len(test_functions)} 个测试")
    print(f"通过: {passed} 个")
    print(f"失败: {failed} 个")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
