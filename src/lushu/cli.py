"""
命令行工具
Command Line Interface for Lushu
"""

import argparse
import sys
from pathlib import Path
from tabulate import tabulate

from .models import (
    TravelItinerary, DaySchedule, Place, Activity,
    Transportation, Accommodation,
    ActivityType, TransportationType
)
from .manager import ItineraryManager


def cmd_list(args):
    """列出所有路书"""
    manager = ItineraryManager(args.storage_dir)
    itineraries = manager.list_itineraries()

    if not itineraries:
        print("没有找到任何路书")
        return

    table_data = []
    for item in itineraries:
        table_data.append([
            Path(item['filepath']).stem,
            item['title'],
            item['destination'],
            f"{item['start_date']} ~ {item['end_date']}"
        ])

    print(tabulate(table_data, headers=['ID', '标题', '目的地', '日期'], tablefmt='grid'))


def cmd_show(args):
    """显示路书详情"""
    manager = ItineraryManager(args.storage_dir)

    try:
        itinerary = manager.load_itinerary(args.filepath)
    except FileNotFoundError:
        print(f"错误: 找不到文件 {args.filepath}")
        return
    except Exception as e:
        print(f"错误: 加载路书失败 - {e}")
        return

    # 显示基本信息
    print(f"\n{'='*60}")
    print(f"  {itinerary.title}")
    print(f"{'='*60}\n")
    print(f"目的地: {itinerary.destination}")
    print(f"日期: {itinerary.start_date} ~ {itinerary.end_date} ({itinerary.get_duration()} 天)")

    if itinerary.travelers:
        print(f"旅行者: {', '.join(itinerary.travelers)}")

    if itinerary.description:
        print(f"\n{itinerary.description}\n")

    # 显示每日行程
    print(f"\n{'='*60}")
    print("详细行程")
    print(f"{'='*60}\n")

    for day in itinerary.daily_schedules:
        print(f"\n第 {day.day_number} 天 - {day.date}", end="")
        if day.title:
            print(f" - {day.title}")
        else:
            print()

        if day.highlights:
            print(f"  亮点: {', '.join(day.highlights)}")

        if day.transportation:
            print("\n  交通:")
            for t in day.transportation:
                print(f"    - {t.departure_place} → {t.arrival_place} ({t.type.value})")

        if day.activities:
            print("\n  活动:")
            for a in day.activities:
                print(f"    - {a.name} ({a.type.value})")
                if a.location:
                    print(f"      地点: {a.location.name}")

        if day.accommodation:
            print(f"\n  住宿: {day.accommodation.name}")

        if day.notes:
            print(f"\n  备注: {day.notes}")

    # 费用统计
    total_cost = itinerary.calculate_total_cost()
    print(f"\n{'='*60}")
    print("费用统计")
    print(f"{'='*60}")
    print(f"预计总费用: {total_cost:.2f} {itinerary.currency}")
    if itinerary.total_budget:
        print(f"预算: {itinerary.total_budget} {itinerary.currency}")
        print(f"剩余: {itinerary.total_budget - total_cost:.2f} {itinerary.currency}")


def cmd_export(args):
    """导出路书为Markdown"""
    manager = ItineraryManager(args.storage_dir)

    try:
        itinerary = manager.load_itinerary(args.filepath)
    except FileNotFoundError:
        print(f"错误: 找不到文件 {args.filepath}")
        return
    except Exception as e:
        print(f"错误: 加载路书失败 - {e}")
        return

    output_path = args.output or f"{Path(args.filepath).stem}.md"
    manager.export_to_markdown(itinerary, output_path)
    print(f"已导出到: {output_path}")


def cmd_stats(args):
    """显示路书统计信息"""
    manager = ItineraryManager(args.storage_dir)

    try:
        itinerary = manager.load_itinerary(args.filepath)
    except FileNotFoundError:
        print(f"错误: 找不到文件 {args.filepath}")
        return
    except Exception as e:
        print(f"错误: 加载路书失败 - {e}")
        return

    stats = manager.get_statistics(itinerary)

    print(f"\n路书统计 - {itinerary.title}\n")
    print(f"旅行天数: {stats['duration']} 天")
    print(f"活动总数: {stats['total_activities']}")
    print(f"交通次数: {stats['total_transportation']}")
    print(f"预计费用: {stats['total_cost']:.2f} {stats['currency']}")

    if stats['budget']:
        print(f"预算: {stats['budget']} {stats['currency']}")

    if stats['activity_types']:
        print("\n活动类型分布:")
        for atype, count in stats['activity_types'].items():
            print(f"  {atype}: {count}")

    if stats['transport_types']:
        print("\n交通方式分布:")
        for ttype, count in stats['transport_types'].items():
            print(f"  {ttype}: {count}")


def cmd_search(args):
    """搜索路书"""
    manager = ItineraryManager(args.storage_dir)
    results = manager.search_itineraries(args.keyword)

    if not results:
        print(f"没有找到包含 '{args.keyword}' 的路书")
        return

    table_data = []
    for item in results:
        table_data.append([
            Path(item['filepath']).stem,
            item['title'],
            item['destination'],
            f"{item['start_date']} ~ {item['end_date']}"
        ])

    print(f"\n找到 {len(results)} 个结果:\n")
    print(tabulate(table_data, headers=['ID', '标题', '目的地', '日期'], tablefmt='grid'))


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='Lushu - 旅游路书管理系统',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '--storage-dir',
        default='./itineraries',
        help='路书存储目录 (默认: ./itineraries)'
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # list 命令
    parser_list = subparsers.add_parser('list', help='列出所有路书')

    # show 命令
    parser_show = subparsers.add_parser('show', help='显示路书详情')
    parser_show.add_argument('filepath', help='路书文件路径')

    # export 命令
    parser_export = subparsers.add_parser('export', help='导出路书为Markdown')
    parser_export.add_argument('filepath', help='路书文件路径')
    parser_export.add_argument('-o', '--output', help='输出文件路径')

    # stats 命令
    parser_stats = subparsers.add_parser('stats', help='显示路书统计信息')
    parser_stats.add_argument('filepath', help='路书文件路径')

    # search 命令
    parser_search = subparsers.add_parser('search', help='搜索路书')
    parser_search.add_argument('keyword', help='搜索关键词')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # 执行对应的命令
    command_handlers = {
        'list': cmd_list,
        'show': cmd_show,
        'export': cmd_export,
        'stats': cmd_stats,
        'search': cmd_search
    }

    handler = command_handlers.get(args.command)
    if handler:
        handler(args)


if __name__ == '__main__':
    main()
