# 路书 (Lushu) - 旅游路书生成工具

一个功能强大的旅游路书生成工具，帮助你创建、管理和分享精美的旅行行程计划。

## 功能特性

- 📝 **结构化数据管理** - 使用JSON格式管理旅行数据
- 🎨 **多格式输出** - 支持生成Markdown和HTML格式的路书
- 📊 **预算管理** - 自动计算和追踪旅行预算
- 🗺️ **详细行程** - 包含每日活动、交通、住宿等完整信息
- 🎒 **行李清单** - 集成行李打包清单
- 🆘 **紧急联系** - 记录紧急联系方式
- ✅ **数据验证** - 验证JSON数据格式正确性

## 快速开始

### 1. 查看示例路书

项目包含一个完整的示例路书 `example_trip.json`，展示了京都5日游的详细行程。

验证示例文件：
```bash
python lushu.py validate example_trip.json
```

### 2. 生成路书

生成Markdown格式：
```bash
python lushu.py generate example_trip.json
```

生成HTML格式：
```bash
python lushu.py generate example_trip.json --format html
```

指定输出文件：
```bash
python lushu.py generate example_trip.json --output my_trip.md
```

### 3. 创建自己的路书

创建模板：
```bash
python lushu.py create
```

这将生成一个 `my_trip_template.json` 文件，你可以基于此模板编辑自己的路书。

## 路书数据结构

### 基本信息
```json
{
  "title": "旅行标题",
  "destination": "目的地",
  "start_date": "2024-01-01",
  "end_date": "2024-01-05",
  "travelers": ["旅行者1", "旅行者2"],
  "notes": "行程概述"
}
```

### 每日行程
```json
{
  "date": "2024-01-01",
  "day_number": 1,
  "title": "第一天主题",
  "activities": [...],
  "transportation": [...],
  "accommodation": {...},
  "notes": "当日备注"
}
```

### 活动信息
```json
{
  "time": "09:00-11:00",
  "title": "活动名称",
  "location": {
    "name": "地点名称",
    "address": "详细地址",
    "coordinates": {"lat": 35.0, "lng": 135.0}
  },
  "description": "活动描述",
  "duration": "2小时",
  "cost": 100,
  "notes": "注意事项"
}
```

### 交通信息
```json
{
  "type": "飞机",
  "departure": {
    "name": "出发地",
    "address": "出发地址"
  },
  "arrival": {
    "name": "目的地",
    "address": "到达地址"
  },
  "departure_time": "08:30",
  "arrival_time": "12:00",
  "number": "CA927",
  "cost": 3500,
  "booking_info": "预订确认号"
}
```

### 住宿信息
```json
{
  "name": "酒店名称",
  "location": {
    "name": "位置",
    "address": "详细地址"
  },
  "check_in": "2024-01-01",
  "check_out": "2024-01-05",
  "room_type": "标准双人间",
  "cost": 4800,
  "booking_info": "预订信息",
  "contact": "联系电话"
}
```

### 预算信息
```json
{
  "category": "交通",
  "estimated": 8000,
  "actual": 7500,
  "notes": "备注"
}
```

## CLI 命令参考

### generate - 生成路书
```bash
python lushu.py generate <input.json> [选项]

选项:
  --output, -o    指定输出文件路径
  --format, -f    输出格式 (md 或 html, 默认: md)
```

### create - 创建模板
```bash
python lushu.py create
```
生成一个路书模板文件 `my_trip_template.json`

### validate - 验证数据
```bash
python lushu.py validate <input.json>
```
验证JSON文件格式是否正确，并显示路书基本信息

## 输出示例

### Markdown 格式
生成的Markdown文件包含：
- 旅行基本信息
- 行程概述
- 每日详细行程
- 预算表格
- 行李清单
- 紧急联系方式

### HTML 格式
生成的HTML文件特点：
- 精美的响应式设计
- 渐变色主题
- 卡片式布局
- 适合打印和分享
- 移动设备友好

## 项目结构

```
lushu/
├── models.py           # 数据模型定义
├── generator.py        # Markdown和HTML生成器
├── lushu.py           # CLI主程序
├── example_trip.json  # 示例路书数据
├── example_trip.md    # 生成的Markdown示例
├── example_trip.html  # 生成的HTML示例
└── README.md          # 项目文档
```

## 使用场景

1. **个人旅行规划** - 详细规划自己的旅行行程
2. **团队旅游** - 为团队旅游创建共享的行程计划
3. **旅游攻略分享** - 生成精美的HTML页面分享旅游经验
4. **旅行预算管理** - 追踪和管理旅行开支
5. **旅行回忆录** - 记录实际旅行过程，填写实际费用

## 开发

### 依赖
- Python 3.7+
- 标准库（无需额外安装）

### 扩展
你可以轻松扩展项目：
- 添加新的输出格式（如PDF）
- 集成地图API显示路线
- 添加费用自动汇率转换
- 集成天气预报API
- 添加照片管理功能

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 致谢

路书 (Lushu) 意为"旅途记录"，希望这个工具能帮助你更好地规划和记录美好的旅程！
