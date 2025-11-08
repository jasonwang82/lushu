# Lushu (路书) - 旅游路书管理系统

一个功能完整的旅游路书（旅行行程）管理系统，帮助你规划、管理和分享旅行行程。

## 功能特点

- **完整的数据模型**：支持行程、活动、交通、住宿等多种旅行元素
- **灵活的管理功能**：创建、保存、加载、导出旅游路书
- **多种导出格式**：支持JSON和Markdown格式导出
- **命令行工具**：提供便捷的CLI工具管理路书
- **统计分析**：自动计算费用、统计活动类型等
- **中文友好**：完整的中文支持

## 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/jasonwang82/lushu.git
cd lushu

# 安装依赖
pip install -r requirements.txt

# 安装包（可选）
pip install -e .
```

### 基本使用

#### 1. 通过代码创建路书

```python
from lushu import (
    TravelItinerary, DaySchedule, Place, Activity,
    Transportation, Accommodation,
    ActivityType, TransportationType,
    ItineraryManager
)

# 创建旅游路书
itinerary = TravelItinerary(
    title="北京3日游",
    destination="北京",
    start_date="2024-10-01",
    end_date="2024-10-03",
    travelers=["张三", "李四"],
    total_budget=5000.0
)

# 添加第一天行程
day1 = DaySchedule(
    date="2024-10-01",
    day_number=1,
    title="抵达北京，游览故宫"
)

# 添加活动
day1.add_activity(Activity(
    name="故宫博物院",
    type=ActivityType.CULTURAL,
    start_time="14:00",
    end_time="17:00",
    location=Place(
        name="故宫博物院",
        address="北京市东城区景山前街4号"
    ),
    cost=60.0
))

# 添加交通
day1.add_transportation(Transportation(
    type=TransportationType.FLIGHT,
    departure_place="上海浦东机场",
    arrival_place="北京首都机场",
    departure_time="08:00",
    arrival_time="10:30",
    cost=800.0
))

# 添加住宿
day1.accommodation = Accommodation(
    name="北京王府井酒店",
    check_in_date="2024-10-01",
    cost=500.0
)

itinerary.add_day_schedule(day1)

# 保存路书
manager = ItineraryManager()
filepath = manager.create_itinerary(itinerary)
print(f"路书已保存: {filepath}")

# 导出为Markdown
manager.export_to_markdown(itinerary, "my_trip.md")
```

#### 2. 运行示例

```bash
# 创建示例路书
python examples/create_itinerary.py
```

这将创建一个完整的北京3日游路书示例，包含：
- 天安门广场、故宫、长城、颐和园等景点
- 详细的交通安排（飞机、地铁、公交等）
- 住宿信息
- 餐饮推荐
- 费用预算

#### 3. 使用命令行工具

```bash
# 列出所有路书
python -m lushu.cli list

# 显示路书详情
python -m lushu.cli show itineraries/北京_20241001_xxxxx.json

# 导出为Markdown
python -m lushu.cli export itineraries/北京_20241001_xxxxx.json -o beijing.md

# 查看统计信息
python -m lushu.cli stats itineraries/北京_20241001_xxxxx.json

# 搜索路书
python -m lushu.cli search 北京
```

如果已安装包，可以直接使用：

```bash
lushu list
lushu show <filepath>
lushu export <filepath> -o output.md
```

## 核心模块

### 数据模型 (models.py)

- **TravelItinerary**: 旅游路书主体
- **DaySchedule**: 每日行程安排
- **Activity**: 活动/景点
- **Transportation**: 交通信息
- **Accommodation**: 住宿信息
- **Place**: 地点信息

### 管理器 (manager.py)

- **ItineraryManager**: 路书管理器，提供CRUD操作
  - `create_itinerary()`: 创建路书
  - `save_itinerary()`: 保存路书
  - `load_itinerary()`: 加载路书
  - `list_itineraries()`: 列出所有路书
  - `export_to_markdown()`: 导出为Markdown
  - `get_statistics()`: 获取统计信息

### 命令行工具 (cli.py)

提供便捷的命令行接口来管理路书。

## 支持的功能

### 活动类型
- 观光 (sightseeing)
- 用餐 (dining)
- 购物 (shopping)
- 娱乐 (entertainment)
- 运动 (sports)
- 文化活动 (cultural)
- 休闲 (relaxation)
- 其他 (other)

### 交通方式
- 飞机 (flight)
- 火车 (train)
- 大巴 (bus)
- 自驾 (car)
- 出租车 (taxi)
- 地铁 (subway)
- 轮渡 (ferry)
- 步行 (walking)
- 其他 (other)

## 项目结构

```
lushu/
├── src/
│   └── lushu/
│       ├── __init__.py
│       ├── models.py       # 数据模型
│       ├── manager.py      # 路书管理器
│       └── cli.py          # 命令行工具
├── examples/
│   ├── create_itinerary.py # 示例代码
│   └── beijing_3day_trip.md # 示例输出
├── tests/
│   └── test_itinerary.py   # 单元测试
├── itineraries/            # 路书存储目录
├── requirements.txt
├── setup.py
└── README.md
```

## 开发

### 运行测试

```bash
python -m pytest tests/
```

### 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 更新日志

### v0.1.0 (2024-11-08)
- 初始版本发布
- 支持完整的路书数据模型
- 提供路书管理功能
- 命令行工具
- Markdown导出功能
- 费用统计功能