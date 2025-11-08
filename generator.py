"""路书生成器 - 生成Markdown和HTML格式的路书"""
from models import TravelItinerary
from typing import Optional


class MarkdownGenerator:
    """Markdown格式生成器"""

    @staticmethod
    def generate(itinerary: TravelItinerary) -> str:
        """生成Markdown格式的路书"""
        lines = []

        # 标题和基本信息
        lines.append(f"# {itinerary.title}")
        lines.append("")
        lines.append(f"**目的地**: {itinerary.destination}")
        lines.append(f"**出行日期**: {itinerary.start_date} 至 {itinerary.end_date}")
        if itinerary.travelers:
            lines.append(f"**同行人员**: {', '.join(itinerary.travelers)}")
        lines.append("")

        # 概述
        if itinerary.notes:
            lines.append("## 行程概述")
            lines.append("")
            lines.append(itinerary.notes)
            lines.append("")

        # 每日行程
        lines.append("## 详细行程")
        lines.append("")

        for day in itinerary.days:
            lines.append(f"### Day {day.day_number}: {day.title}")
            lines.append(f"**日期**: {day.date}")
            lines.append("")

            # 交通信息
            if day.transportation:
                lines.append("#### 交通")
                for trans in day.transportation:
                    lines.append(f"- **{trans.type}**")
                    if trans.number:
                        lines.append(f"  - 班次: {trans.number}")
                    lines.append(f"  - 出发: {trans.departure.name} ({trans.departure_time})")
                    lines.append(f"  - 到达: {trans.arrival.name} ({trans.arrival_time})")
                    if trans.cost:
                        lines.append(f"  - 费用: ¥{trans.cost}")
                    if trans.booking_info:
                        lines.append(f"  - 预订信息: {trans.booking_info}")
                    if trans.notes:
                        lines.append(f"  - 备注: {trans.notes}")
                lines.append("")

            # 活动安排
            if day.activities:
                lines.append("#### 活动安排")
                for activity in day.activities:
                    lines.append(f"**{activity.time}** - {activity.title}")
                    if activity.location:
                        lines.append(f"- 地点: {activity.location.name}")
                        if activity.location.address:
                            lines.append(f"  - 地址: {activity.location.address}")
                    if activity.description:
                        lines.append(f"- 说明: {activity.description}")
                    if activity.duration:
                        lines.append(f"- 时长: {activity.duration}")
                    if activity.cost:
                        lines.append(f"- 费用: ¥{activity.cost}")
                    if activity.notes:
                        lines.append(f"- 注意: {activity.notes}")
                    lines.append("")

            # 住宿信息
            if day.accommodation:
                acc = day.accommodation
                lines.append("#### 住宿")
                lines.append(f"- **酒店**: {acc.name}")
                lines.append(f"- **地址**: {acc.location.name}")
                if acc.location.address:
                    lines.append(f"  - {acc.location.address}")
                if acc.room_type:
                    lines.append(f"- **房型**: {acc.room_type}")
                lines.append(f"- **入住**: {acc.check_in}")
                lines.append(f"- **退房**: {acc.check_out}")
                if acc.cost:
                    lines.append(f"- **费用**: ¥{acc.cost}")
                if acc.contact:
                    lines.append(f"- **联系方式**: {acc.contact}")
                if acc.booking_info:
                    lines.append(f"- **预订信息**: {acc.booking_info}")
                if acc.notes:
                    lines.append(f"- **备注**: {acc.notes}")
                lines.append("")

            # 当日备注
            if day.notes:
                lines.append(f"**备注**: {day.notes}")
                lines.append("")

            lines.append("---")
            lines.append("")

        # 预算信息
        if itinerary.budget:
            lines.append("## 预算")
            lines.append("")
            lines.append("| 类别 | 预估费用 | 实际费用 | 备注 |")
            lines.append("|------|----------|----------|------|")

            total_budget = itinerary.get_total_budget()

            for item in itinerary.budget:
                actual = f"¥{item.actual}" if item.actual else "-"
                notes = item.notes if item.notes else ""
                lines.append(f"| {item.category} | ¥{item.estimated} | {actual} | {notes} |")

            lines.append(f"| **总计** | **¥{total_budget['estimated_total']}** | **¥{total_budget['actual_total']}** | |")
            lines.append("")

        # 行李清单
        if itinerary.packing_list:
            lines.append("## 行李清单")
            lines.append("")
            for item in itinerary.packing_list:
                lines.append(f"- [ ] {item}")
            lines.append("")

        # 紧急联系方式
        if itinerary.emergency_contacts:
            lines.append("## 紧急联系方式")
            lines.append("")
            for name, contact in itinerary.emergency_contacts.items():
                lines.append(f"- **{name}**: {contact}")
            lines.append("")

        return "\n".join(lines)


class HTMLGenerator:
    """HTML格式生成器"""

    @staticmethod
    def generate(itinerary: TravelItinerary) -> str:
        """生成HTML格式的路书"""
        html = []

        # HTML头部
        html.append("<!DOCTYPE html>")
        html.append('<html lang="zh-CN">')
        html.append("<head>")
        html.append('    <meta charset="UTF-8">')
        html.append('    <meta name="viewport" content="width=device-width, initial-scale=1.0">')
        html.append(f"    <title>{itinerary.title}</title>")
        html.append("    <style>")
        html.append(HTMLGenerator._get_css())
        html.append("    </style>")
        html.append("</head>")
        html.append("<body>")

        # 页面容器
        html.append('    <div class="container">')

        # 标题和基本信息
        html.append(f'        <h1>{itinerary.title}</h1>')
        html.append('        <div class="info-box">')
        html.append(f'            <p><strong>目的地:</strong> {itinerary.destination}</p>')
        html.append(f'            <p><strong>出行日期:</strong> {itinerary.start_date} 至 {itinerary.end_date}</p>')
        if itinerary.travelers:
            html.append(f'            <p><strong>同行人员:</strong> {", ".join(itinerary.travelers)}</p>')
        html.append('        </div>')

        # 概述
        if itinerary.notes:
            html.append('        <h2>行程概述</h2>')
            html.append(f'        <p>{itinerary.notes}</p>')

        # 每日行程
        html.append('        <h2>详细行程</h2>')

        for day in itinerary.days:
            html.append('        <div class="day-card">')
            html.append(f'            <h3>Day {day.day_number}: {day.title}</h3>')
            html.append(f'            <p class="date">{day.date}</p>')

            # 交通信息
            if day.transportation:
                html.append('            <div class="section">')
                html.append('                <h4>🚗 交通</h4>')
                for trans in day.transportation:
                    html.append('                <div class="item">')
                    html.append(f'                    <p><strong>{trans.type}</strong>')
                    if trans.number:
                        html.append(f' {trans.number}')
                    html.append('</p>')
                    html.append(f'                    <p>出发: {trans.departure.name} ({trans.departure_time})</p>')
                    html.append(f'                    <p>到达: {trans.arrival.name} ({trans.arrival_time})</p>')
                    if trans.cost:
                        html.append(f'                    <p>费用: ¥{trans.cost}</p>')
                    if trans.booking_info:
                        html.append(f'                    <p><em>预订: {trans.booking_info}</em></p>')
                    html.append('                </div>')
                html.append('            </div>')

            # 活动安排
            if day.activities:
                html.append('            <div class="section">')
                html.append('                <h4>📍 活动安排</h4>')
                for activity in day.activities:
                    html.append('                <div class="activity">')
                    html.append(f'                    <p class="time">{activity.time}</p>')
                    html.append(f'                    <p class="activity-title">{activity.title}</p>')
                    if activity.location:
                        html.append(f'                    <p class="location">📌 {activity.location.name}</p>')
                        if activity.location.address:
                            html.append(f'                    <p class="address">{activity.location.address}</p>')
                    if activity.description:
                        html.append(f'                    <p>{activity.description}</p>')
                    if activity.duration or activity.cost:
                        html.append('                    <p class="meta">')
                        if activity.duration:
                            html.append(f'⏱️ {activity.duration}')
                        if activity.cost:
                            html.append(f' | 💰 ¥{activity.cost}')
                        html.append('</p>')
                    if activity.notes:
                        html.append(f'                    <p class="note">💡 {activity.notes}</p>')
                    html.append('                </div>')
                html.append('            </div>')

            # 住宿信息
            if day.accommodation:
                acc = day.accommodation
                html.append('            <div class="section">')
                html.append('                <h4>🏨 住宿</h4>')
                html.append('                <div class="item">')
                html.append(f'                    <p><strong>{acc.name}</strong></p>')
                html.append(f'                    <p>📍 {acc.location.name}</p>')
                if acc.location.address:
                    html.append(f'                    <p class="address">{acc.location.address}</p>')
                if acc.room_type:
                    html.append(f'                    <p>房型: {acc.room_type}</p>')
                html.append(f'                    <p>入住: {acc.check_in} | 退房: {acc.check_out}</p>')
                if acc.cost:
                    html.append(f'                    <p>费用: ¥{acc.cost}</p>')
                if acc.contact:
                    html.append(f'                    <p>联系: {acc.contact}</p>')
                if acc.booking_info:
                    html.append(f'                    <p><em>预订: {acc.booking_info}</em></p>')
                html.append('                </div>')
                html.append('            </div>')

            # 当日备注
            if day.notes:
                html.append(f'            <div class="notes">💡 {day.notes}</div>')

            html.append('        </div>')

        # 预算信息
        if itinerary.budget:
            html.append('        <h2>💰 预算</h2>')
            html.append('        <table>')
            html.append('            <thead>')
            html.append('                <tr>')
            html.append('                    <th>类别</th>')
            html.append('                    <th>预估费用</th>')
            html.append('                    <th>实际费用</th>')
            html.append('                    <th>备注</th>')
            html.append('                </tr>')
            html.append('            </thead>')
            html.append('            <tbody>')

            total_budget = itinerary.get_total_budget()

            for item in itinerary.budget:
                actual = f"¥{item.actual}" if item.actual else "-"
                notes = item.notes if item.notes else ""
                html.append('                <tr>')
                html.append(f'                    <td>{item.category}</td>')
                html.append(f'                    <td>¥{item.estimated}</td>')
                html.append(f'                    <td>{actual}</td>')
                html.append(f'                    <td>{notes}</td>')
                html.append('                </tr>')

            html.append('                <tr class="total">')
            html.append('                    <td><strong>总计</strong></td>')
            html.append(f'                    <td><strong>¥{total_budget["estimated_total"]}</strong></td>')
            html.append(f'                    <td><strong>¥{total_budget["actual_total"]}</strong></td>')
            html.append('                    <td></td>')
            html.append('                </tr>')
            html.append('            </tbody>')
            html.append('        </table>')

        # 行李清单
        if itinerary.packing_list:
            html.append('        <h2>🎒 行李清单</h2>')
            html.append('        <ul class="packing-list">')
            for item in itinerary.packing_list:
                html.append(f'            <li>{item}</li>')
            html.append('        </ul>')

        # 紧急联系方式
        if itinerary.emergency_contacts:
            html.append('        <h2>🆘 紧急联系方式</h2>')
            html.append('        <div class="emergency-contacts">')
            for name, contact in itinerary.emergency_contacts.items():
                html.append(f'            <p><strong>{name}:</strong> {contact}</p>')
            html.append('        </div>')

        # 关闭容器和body
        html.append('    </div>')
        html.append('</body>')
        html.append('</html>')

        return "\n".join(html)

    @staticmethod
    def _get_css() -> str:
        """获取CSS样式"""
        return """
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
        }

        h1 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 2.5em;
            text-align: center;
        }

        h2 {
            color: #764ba2;
            margin-top: 30px;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid #667eea;
        }

        h3 {
            color: #667eea;
            margin-bottom: 10px;
        }

        h4 {
            color: #764ba2;
            margin-top: 15px;
            margin-bottom: 10px;
        }

        .info-box {
            background: #f8f9ff;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            border-left: 4px solid #667eea;
        }

        .info-box p {
            margin: 5px 0;
        }

        .day-card {
            background: #fff;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }

        .day-card:hover {
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.15);
            transition: box-shadow 0.3s;
        }

        .date {
            color: #666;
            font-style: italic;
            margin-bottom: 15px;
        }

        .section {
            margin: 15px 0;
        }

        .item {
            background: #f8f9ff;
            padding: 15px;
            border-radius: 6px;
            margin: 10px 0;
        }

        .activity {
            background: #f8f9ff;
            padding: 15px;
            border-radius: 6px;
            margin: 10px 0;
            border-left: 3px solid #667eea;
        }

        .time {
            color: #667eea;
            font-weight: bold;
            font-size: 1.1em;
        }

        .activity-title {
            font-weight: bold;
            font-size: 1.2em;
            margin: 5px 0;
        }

        .location {
            color: #764ba2;
            font-weight: 500;
        }

        .address {
            color: #888;
            font-size: 0.9em;
        }

        .meta {
            color: #666;
            font-size: 0.9em;
            margin-top: 5px;
        }

        .note {
            background: #fff9e6;
            padding: 10px;
            border-radius: 4px;
            margin-top: 10px;
            font-size: 0.95em;
        }

        .notes {
            background: #fff9e6;
            padding: 15px;
            border-radius: 6px;
            margin-top: 15px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }

        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #e0e0e0;
        }

        th {
            background: #667eea;
            color: white;
            font-weight: 600;
        }

        tr:hover {
            background: #f8f9ff;
        }

        tr.total {
            background: #f0f0f0;
            font-weight: bold;
        }

        .packing-list {
            list-style: none;
            padding-left: 0;
        }

        .packing-list li {
            padding: 8px;
            margin: 5px 0;
            background: #f8f9ff;
            border-radius: 4px;
        }

        .packing-list li:before {
            content: "☐ ";
            margin-right: 10px;
            color: #667eea;
        }

        .emergency-contacts {
            background: #ffebee;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #d32f2f;
        }

        .emergency-contacts p {
            margin: 8px 0;
        }

        @media print {
            body {
                background: white;
                padding: 0;
            }

            .container {
                box-shadow: none;
            }
        }
        """
