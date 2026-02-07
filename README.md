# Dida Weekly Tag Visualization (Unofficial)

[English](#english) | [中文](#中文)

## English

A Python/Streamlit tool to visualize your weekly tasks from Dida365/TickTick CSV backups.

## Features
- Weekly summary from any selected date (Sunday to Saturday).
- Consistent tag color mapping across charts.
- Light/Dark theme toggle.
- Quick navigation: previous week, next week, and back to today.
- Tag filters (include/exclude).
- Summary metrics (total hours, average per day, top tags).
- Export chart as PNG.

## Requirements
- Python 3.9+
- Packages: streamlit, pandas, matplotlib, seaborn, numpy

## Install
```bash
pip install streamlit pandas matplotlib seaborn numpy
```

## Run
```bash
streamlit run tt_weekly_tags_web.py
```

## Disclaimer
This project is an open-source tool developed by an individual developer and is not affiliated with, associated with, authorized by, endorsed by, or in any way officially connected with Dida365 (TickTick) or any of its subsidiaries or affiliates.

The official Dida365 website can be found at https://dida365.com.

The names Dida365 and TickTick as well as related names, marks, emblems and images are registered trademarks of their respective owners.

## Screenshots
Light theme: ![Light theme](dida-weekly-2025-12-21.png)

Dark theme: ![Dark theme](dida-weekly-2026-02-01.png)

## Data Format
Use the CSV export from TickTick (the app expects the default export layout). The file uploader handles UTF-8 and UTF-16 encodings.

## Privacy
- Runs purely locally (or on your own server).
- You export your own CSV from TickTick and load it yourself.
- Data stays on your machine and is not uploaded anywhere.

## Notes
- Tags are case-insensitive and trimmed before color mapping.
- Small slices in the donut are grouped into "Other" and detailed below.
- The daily chart always shows a full Sunday-to-Saturday week, even when a day has no data.

## Contributing
- Fork the repo and create a feature branch.
- Keep changes focused and document UI/behavior updates in the README.
- Prefer small, incremental commits with clear messages.
- Run the app locally to verify changes before opening a PR.

## License
MIT

Copyright (c) 2026 MingshuoXu

You are free to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of this software, as long as you include the copyright notice and the MIT license text in all copies or substantial portions.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.

---

## 中文

一个 Python/Streamlit 工具，用于可视化 Dida365/TickTick 的每周任务（基于 CSV 备份，按标签）。

### 功能
- 选择任意日期查看该周（周日到周六）。
- 标签颜色在各图中保持一致。
- 支持深色/浅色主题切换。
- 快速导航：上一周、下一周、回到今天。
- 标签筛选（包含/排除）。
- 汇总指标（总时长、日均时长、Top 标签）。
- 导出图表为 PNG。

### 环境要求
- Python 3.9+
- 依赖包：streamlit、pandas、matplotlib、seaborn、numpy

### 安装
```bash
pip install streamlit pandas matplotlib seaborn numpy
```

### 运行
```bash
streamlit run tt_weekly_tags_web.py
```

### 免责声明
本项目为个人开发的开源工具，与 Dida365（TickTick）及其子公司或关联公司无任何隶属、授权、认可或官方关联关系。

Dida365 官方网站：https://dida365.com。

Dida365、TickTick 以及相关名称、标识、徽标和图片均为其各自权利人的注册商标。

### 截图
浅色主题：![浅色主题](dida-weekly-2025-12-21.png)

深色主题：![深色主题](dida-weekly-2026-02-01.png)

### 数据格式
使用滴答清单（TickTick）的 CSV 导出文件（程序按默认导出格式解析）。上传器支持 UTF-8 和 UTF-16 编码。

### 隐私说明
- 仅在本地运行（或你的自有服务器）。
- CSV 由用户自行从滴答清单（TickTick）导出并本地导入。
- 数据只保留在你的电脑上，不会上传到任何地方。

### 备注
- 标签会做大小写与空格归一化后再匹配颜色。
- 占比很小的标签会合并为 "Other"，并在下方细分展示。
- 右侧柱状图会固定显示完整的周日到周六，即使某天没有数据。

### 参与开发
- 建议先 Fork 仓库并新建功能分支。
- 变更尽量保持小而清晰，并在 README 中记录 UI/行为变化。
- 提交信息保持简洁明确，便于回溯。
- 提交前请本地运行确认效果，再发起 PR。

### 许可证
MIT

Copyright (c) 2026 MingshuoXu

你可以自由地使用、复制、修改、合并、发布、分发、再许可和/或销售本软件的副本，但需要在所有副本或重要部分中保留版权声明与 MIT 许可文本。

本软件按“原样”提供，不提供任何明示或暗示的保证，包括但不限于适销性、特定用途适用性和非侵权保证。
