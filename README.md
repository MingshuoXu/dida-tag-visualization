# Dida Weekly Report (Streamlit)

[English](#english) | [中文](#中文)

## English

A Streamlit app that visualizes Dida (TickTick) CSV exports as a weekly report with a donut chart, small-tag detail view, and a daily stacked bar chart. Runs locally so your CSV data stays on your machine.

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
python -m venv .venv
.venv\Scripts\activate
pip install streamlit pandas matplotlib seaborn numpy
```

## Run
```bash
streamlit run dida_web.py
```

## Screenshots
Light theme: ![Light theme](dida-weekly-2025-12-21.png)

Dark theme: ![Dark theme](dida-weekly-2026-02-01.png)

## Data Format
Use the CSV export from Dida/TickTick (the app expects the default export layout). The file uploader handles UTF-8 and UTF-16 encodings.

## Privacy & Security
- Runs locally only; there is no server-side processing.
- You export your own CSV from Dida/TickTick and load it yourself.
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

---

## 中文

一个 Streamlit 应用，用于把滴答清单（TickTick）的 CSV 备份生成周报，可视化包括：环形饼图、小标签细节视图和每日堆叠柱状图。应用仅本地运行，数据保留在你的电脑上。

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
python -m venv .venv
.venv\Scripts\activate
pip install streamlit pandas matplotlib seaborn numpy
```

### 运行
```bash
streamlit run dida_web.py
```

### 截图
浅色主题：![浅色主题](dida-weekly-2025-12-21.png)

深色主题：![深色主题](dida-weekly-2026-02-01.png)

### 数据格式
使用滴答清单/ TickTick 的 CSV 导出文件（程序按默认导出格式解析）。上传器支持 UTF-8 和 UTF-16 编码。

### 数据安全
- 仅在本地运行，不依赖任何远程服务。
- CSV 由用户自行从滴答清单/ TickTick 导出并本地导入。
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
