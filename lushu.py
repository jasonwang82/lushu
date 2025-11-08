#!/usr/bin/env python3
"""路书 (Lushu) - 旅游路书生成工具

用法:
    python lushu.py generate <input.json> [--output <output_file>] [--format <md|html>]
    python lushu.py create
    python lushu.py validate <input.json>

命令:
    generate    从JSON文件生成路书
    create      交互式创建新的路书
    validate    验证JSON格式是否正确
"""

import argparse
import json
import sys
from pathlib import Path
from models import TravelItinerary
from generator import MarkdownGenerator, HTMLGenerator


def generate_itinerary(input_file: str, output_file: str = None, format: str = 'md'):
    """生成路书"""
    try:
        # 读取JSON文件
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 创建路书对象
        itinerary = TravelItinerary.from_dict(data)

        # 生成路书
        if format == 'md':
            content = MarkdownGenerator.generate(itinerary)
            default_output = input_file.replace('.json', '.md')
        elif format == 'html':
            content = HTMLGenerator.generate(itinerary)
            default_output = input_file.replace('.json', '.html')
        else:
            print(f"错误: 不支持的格式 '{format}'。支持的格式: md, html")
            sys.exit(1)

        # 输出文件
        output = output_file or default_output
        with open(output, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"✅ 路书已成功生成: {output}")
        print(f"📊 统计信息:")
        print(f"   - 行程天数: {len(itinerary.days)} 天")
        print(f"   - 活动数量: {sum(len(day.activities) for day in itinerary.days)} 个")

        # 显示预算信息
        budget_info = itinerary.get_total_budget()
        if budget_info['estimated_total'] > 0:
            print(f"   - 预估总费用: ¥{budget_info['estimated_total']}")
            if budget_info['actual_total'] > 0:
                print(f"   - 实际总费用: ¥{budget_info['actual_total']}")
                diff = budget_info['actual_total'] - budget_info['estimated_total']
                if diff > 0:
                    print(f"   - 超出预算: ¥{diff}")
                else:
                    print(f"   - 节省: ¥{abs(diff)}")

    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 '{input_file}'")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ 错误: JSON格式不正确")
        print(f"   {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def validate_itinerary(input_file: str):
    """验证路书JSON文件"""
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 尝试创建路书对象
        itinerary = TravelItinerary.from_dict(data)

        print(f"✅ JSON文件格式正确")
        print(f"📋 路书信息:")
        print(f"   - 标题: {itinerary.title}")
        print(f"   - 目的地: {itinerary.destination}")
        print(f"   - 日期: {itinerary.start_date} 至 {itinerary.end_date}")
        print(f"   - 天数: {len(itinerary.days)} 天")

        # 检查每一天
        for day in itinerary.days:
            activity_count = len(day.activities)
            trans_count = len(day.transportation)
            print(f"   - Day {day.day_number}: {activity_count} 个活动, {trans_count} 个交通")

    except FileNotFoundError:
        print(f"❌ 错误: 找不到文件 '{input_file}'")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ 错误: JSON格式不正确")
        print(f"   {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 错误: 数据验证失败")
        print(f"   {e}")
        sys.exit(1)


def create_template():
    """创建路书模板"""
    template = {
        "title": "我的旅行",
        "destination": "目的地",
        "start_date": "2024-01-01",
        "end_date": "2024-01-03",
        "travelers": ["旅行者1"],
        "notes": "旅行概述",
        "days": [
            {
                "date": "2024-01-01",
                "day_number": 1,
                "title": "第一天",
                "transportation": [],
                "activities": [
                    {
                        "time": "09:00-11:00",
                        "title": "活动名称",
                        "location": {
                            "name": "地点名称",
                            "address": "详细地址"
                        },
                        "description": "活动描述",
                        "duration": "2小时",
                        "cost": 100,
                        "notes": "注意事项"
                    }
                ],
                "accommodation": None,
                "notes": "当日备注"
            }
        ],
        "budget": [
            {
                "category": "交通",
                "estimated": 1000,
                "actual": None,
                "notes": ""
            }
        ],
        "packing_list": [
            "护照",
            "手机",
            "充电器"
        ],
        "emergency_contacts": {
            "紧急联系人": "电话号码"
        }
    }

    output_file = "my_trip_template.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(template, f, ensure_ascii=False, indent=2)

    print(f"✅ 模板已创建: {output_file}")
    print(f"📝 请编辑此文件，然后使用以下命令生成路书:")
    print(f"   python lushu.py generate {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description='路书 (Lushu) - 旅游路书生成工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 从JSON生成Markdown路书
  python lushu.py generate example_trip.json

  # 生成HTML格式
  python lushu.py generate example_trip.json --format html

  # 指定输出文件
  python lushu.py generate example_trip.json --output my_trip.md

  # 创建模板
  python lushu.py create

  # 验证JSON文件
  python lushu.py validate example_trip.json
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='命令')

    # generate 命令
    generate_parser = subparsers.add_parser('generate', help='从JSON文件生成路书')
    generate_parser.add_argument('input', help='输入的JSON文件')
    generate_parser.add_argument('--output', '-o', help='输出文件路径')
    generate_parser.add_argument(
        '--format', '-f',
        choices=['md', 'html'],
        default='md',
        help='输出格式 (默认: md)'
    )

    # create 命令
    create_parser = subparsers.add_parser('create', help='创建路书模板')

    # validate 命令
    validate_parser = subparsers.add_parser('validate', help='验证JSON文件格式')
    validate_parser.add_argument('input', help='要验证的JSON文件')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == 'generate':
        generate_itinerary(args.input, args.output, args.format)
    elif args.command == 'create':
        create_template()
    elif args.command == 'validate':
        validate_itinerary(args.input)


if __name__ == '__main__':
    main()
