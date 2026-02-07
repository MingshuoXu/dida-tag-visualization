import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
from datetime import datetime, timedelta
import seaborn as sns
import numpy as np

# ================= 页面配置 =================
st.set_page_config(page_title="Dida Weekly Report", layout="wide")

# 设置中文字体（解决Matplotlib中文乱码）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# ================= 核心逻辑 (你的原始代码) =================

@st.cache_data # 添加缓存，避免每次切日期都重新读取CSV
def process_data(uploaded_file):
    """
    读取并清洗数据
    """
    # 定义列名
    column_names = [
        "Folder Name","List Name","Title","Kind","Tags","Content",
        "Is Check list","Start Date","Due Date","Reminder","Repeat",
        "Priority","Status","Created Time","Completed Time","Order",
        "Timezone","Is All Day","Is Floating","Column Name",
        "Column Order","View Mode","taskId","parentId"
    ]

    try:
        # 读取 CSV (Streamlit 的 uploaded_file 可以直接被 pandas 读取)
        df = pd.read_csv(
            uploaded_file, 
            skiprows=6, 
            names=column_names, 
            encoding='utf-8', # 如果报错尝试 'utf-16'
            sep=',', 
            on_bad_lines='skip'
        )
    except UnicodeDecodeError:
        # 容错：尝试 utf-16
        uploaded_file.seek(0)
        df = pd.read_csv(
            uploaded_file, 
            skiprows=6, 
            names=column_names, 
            encoding='utf-16', 
            sep=',', 
            on_bad_lines='skip'
        )

    # --- 时间清洗 ---
    for col in ['Start Date', 'Due Date', 'Completed Time']:
        df[col] = pd.to_datetime(df[col], errors='coerce').dt.tz_localize(None)

    # --- 筛选已完成任务 ---
    df_completed = df[df['Status'] == 2].copy()
    
    # --- 计算时长 ---
    df_completed['Duration_Hours'] = (df_completed['Due Date'] - df_completed['Start Date']).dt.total_seconds() / 3600
    df_completed = df_completed[df_completed['Duration_Hours'] > 0]

    # --- 处理标签 ---
    df_completed['Tags'] = df_completed['Tags'].fillna('untagged')
    df_exploded = df_completed.assign(Tags=df_completed['Tags'].str.split(',')).explode('Tags')
    df_exploded['Tags'] = df_exploded['Tags'].str.strip()

    return df_exploded

def get_weekly_data(df, target_date):
    """
    获取指定日期所在周的数据
    """
    # 计算该周的周日（Start）和周六（End）
    idx = (target_date.weekday() + 1) % 7 
    start_of_week = target_date - timedelta(days=idx)
    # 将 start_of_week 转为 datetime (因为 st.date_input 返回的是 date)
    start_of_week = datetime.combine(start_of_week, datetime.min.time())
    
    end_of_week = start_of_week + timedelta(days=6, hours=23, minutes=59, seconds=59)
    
    mask = (df['Start Date'] >= start_of_week) & (df['Start Date'] <= end_of_week)
    return df[mask].copy(), start_of_week, end_of_week

def visualize_stats(weekly_df, start_date, end_date, theme):
    """
    可视化核心函数 (修改版：返回 fig 对象)
    """
    if weekly_df.empty:
        return None

    # --- Tag color rules ---
    work_tags = {'work', '工作'}
    research_tags = {'research'}
    rest_tags = {'rest', '休息', '休閒'}
    routine_tags = {'routine', '日常', '例行'}
    leisure_tags = {'leisure', '休闲', '休閒'}
    personal_tags = {'personal', '个人', '個人'}
    workout_tags = {'workout', '锻炼', '运动'}
    review_tags = {'review', '复盘', '回顾'}
    
    work_color = '#C0392B'
    research_color = '#E74C3C'
    green_color = '#27AE60'
    purple_color = '#8E44AD'
    yellow_dark_color = '#F1C40F'
    yellow_light_color = '#F7DC6F'
    workout_review_color = "#117402"
    base_palette_name = 'Blues'

    # 数据准备
    total_stats = weekly_df.groupby('Tags')['Duration_Hours'].sum().sort_values(ascending=False)
    all_tags = total_stats.index.tolist()

    # 生成颜色映射
    color_map = {}
    non_highlight_tags = [t for t in all_tags if t not in work_tags and t not in research_tags 
                          and t not in rest_tags and t not in routine_tags and t not in leisure_tags 
                          and t not in personal_tags and t not in workout_tags and t not in review_tags]
    blue_palette = sns.color_palette(base_palette_name, len(non_highlight_tags) + 2)[2:] 
    
    blue_idx = 0
    for tag in all_tags:
        tag_key = str(tag).strip().lower()
        if tag_key in work_tags: color_map[tag] = work_color
        elif tag_key in research_tags: color_map[tag] = research_color
        elif tag_key in rest_tags: color_map[tag] = green_color
        elif tag_key in routine_tags: color_map[tag] = purple_color
        elif tag_key in leisure_tags: color_map[tag] = yellow_dark_color
        elif tag_key in personal_tags: color_map[tag] = yellow_light_color
        elif tag_key in workout_tags or tag_key in review_tags: color_map[tag] = workout_review_color
        else:
            if blue_idx >= len(blue_palette): blue_idx = 0
            color_map[tag] = blue_palette[blue_idx]
            blue_idx += 1

    # Theme colors
    if theme == "Light":
        theme_colors = {
            "fig_bg": "#f5f5f7",
            "panel_bg": "#ffffff",
            "text": "#222222",
            "text_muted": "#444444",
            "grid": "#e0e0e0",
            "label_light": "#ffffff",
            "label_dark": "#111111",
            "other_label": "#555555",
            "connector": "#999999",
            "small_text": "#444444",
            "other_wedge": "#b0b5bd",
        }
    else:
        theme_colors = {
            "fig_bg": "#0f1116",
            "panel_bg": "#161a22",
            "text": "#e6e6e6",
            "text_muted": "#d9d9d9",
            "grid": "#2a2f3a",
            "label_light": "#f0f0f0",
            "label_dark": "#101010",
            "other_label": "#c7c7c7",
            "connector": "#7a7a7a",
            "small_text": "#d0d0d0",
            "other_wedge": "#555a63",
        }

    # Draw
    fig = plt.figure(figsize=(12, 6.5), facecolor=theme_colors["fig_bg"])
    gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.2], height_ratios=[2.7, 0.3], wspace=0.3, hspace=0.25)
    
    # --- 左上: 饼图 ---
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor(theme_colors["panel_bg"])
    
    total_hours = total_stats.sum()
    small_pct_threshold = 0.05
    small_mask = (total_stats / total_hours) < small_pct_threshold
    small_stats = total_stats[small_mask]
    pie_stats = total_stats[~small_mask].copy()
    if not small_stats.empty:
        pie_stats.loc['Other'] = small_stats.sum()

    def _pie_autopct(pct):
        hours = total_hours * pct / 100.0
        return f"{pct:.1f}%\n({hours:.1f}h)"

    # 计算 startangle (为了把 Other 放到底部/左侧)
    pie_labels = pie_stats.index.tolist()
    startangle = 140
    if 'Other' in pie_labels:
        other_idx = pie_labels.index('Other')
        fractions = (pie_stats / total_hours).tolist()
        angle_before = sum(fractions[:other_idx]) * 360.0
        angle_other = fractions[other_idx] * 360.0
        startangle = (270 - (angle_before + angle_other / 2.0)) % 360

    explode = [
        0.08 if tag in work_tags or tag in research_tags
        else 0.06 if tag in routine_tags
        else 0.04 if tag in rest_tags
        else 0.03 if tag in leisure_tags or tag in personal_tags
        else 0.10 if tag == 'Other'
        else 0
        for tag in pie_stats.index
    ]

    wedges, texts, autotexts = ax1.pie(
        pie_stats,
        labels=pie_stats.index,
        autopct=_pie_autopct,
        startangle=startangle,
        colors=[theme_colors["other_wedge"] if tag == 'Other' else color_map.get(tag, '#B0B0B0') for tag in pie_stats.index],
        explode=explode,
        pctdistance=0.80,
        textprops={'fontsize': 11, 'color': theme_colors["text_muted"]},
        wedgeprops={'width': 0.4, 'edgecolor': 'white', 'linewidth': 2}
    )

    # 饼图文字样式
    def _is_dark(color_rgba):
        r, g, b, _ = color_rgba
        return (0.299 * r + 0.587 * g + 0.114 * b) < 0.5

    for i, _ in enumerate(wedges):
        tag = pie_stats.index[i]
        tag_key = str(tag).strip().lower()
        # (这里为了简洁省略了详细的 if-else，逻辑同你原代码，设置颜色和字体)
        color_to_set = '#d9d9d9'
        if tag_key in work_tags: color_to_set = work_color
        elif tag_key in research_tags: color_to_set = research_color
        elif tag_key in rest_tags: color_to_set = green_color
        elif tag_key in routine_tags: color_to_set = purple_color
        elif tag_key in leisure_tags: color_to_set = yellow_dark_color
        elif tag_key in personal_tags: color_to_set = yellow_light_color
        elif tag_key in workout_tags or tag_key in review_tags: color_to_set = workout_review_color
        
        texts[i].set_color(color_to_set if tag != 'Other' else theme_colors["other_label"])
        texts[i].set_weight('bold')
        texts[i].set_fontsize(13 if tag != 'Other' else 11)
        autotexts[i].set_color(theme_colors["label_light"] if _is_dark(wedges[i].get_facecolor()) else theme_colors["label_dark"])

    # 调整 Other 标签位置
    if 'Other' in pie_stats.index:
        other_idx = pie_stats.index.get_loc('Other')
        texts[other_idx].set_position((0, -1.35))
        texts[other_idx].set_ha('center')
        autotexts[other_idx].set_position((0, -1.55))
        autotexts[other_idx].set_ha('center')
        autotexts[other_idx].set_text(autotexts[other_idx].get_text().replace("\n", "/"))

    # --- 左下: 细节图 ---
    ax1_detail = fig.add_subplot(gs[1, 0])
    ax1_detail.set_facecolor(theme_colors["panel_bg"])
    pos = ax1_detail.get_position()
    ax1_detail.set_position([pos.x0 + pos.width * 0.4, pos.y0, pos.width * 0.2, pos.height])

    if small_stats.empty:
        ax1_detail.axis('off')
    else:
        small_stats_sorted = small_stats.sort_values(ascending=True)
        bar_colors_small = [color_map.get(tag, '#B0B0B0') for tag in small_stats_sorted.index]
        ax1_detail.barh(small_stats_sorted.index, small_stats_sorted.values, color=bar_colors_small)
        # 添加文字
        for i, (tag, hours) in enumerate(small_stats_sorted.items()):
            pct = (hours / total_hours) * 100.0
            ax1_detail.text(hours + 0.05, i, f"{hours:.1f}h/({pct:.1f}%)", va='center', fontsize=8, color=theme_colors["small_text"])
        
        ax1_detail.set_xlim(0, max(1.0, small_stats_sorted.max()))
        ax1_detail.set_xticks([])
        ax1_detail.spines['top'].set_visible(False)
        ax1_detail.spines['right'].set_visible(False)
        ax1_detail.spines['left'].set_visible(False)
        ax1_detail.spines['bottom'].set_visible(False)
        ax1_detail.tick_params(axis='y', labelsize=9)
        for label in ax1_detail.get_yticklabels():
            tag = label.get_text()
            label.set_color(color_map.get(tag, theme_colors["text_muted"]))

    # 连线 (ConnectionPatch)
    if 'Other' in pie_stats.index and not small_stats.empty:
        other_wedge = wedges[pie_stats.index.get_loc('Other')]
        theta1, theta2 = other_wedge.theta1, other_wedge.theta2
        center, r = other_wedge.center, other_wedge.r
        x1 = r * 1.1 * np.cos(np.deg2rad(theta1)) + center[0]
        y1 = r * 1.1 * np.sin(np.deg2rad(theta1)) + center[1]
        x2 = r * 1.1 * np.cos(np.deg2rad(theta2)) + center[0]
        y2 = r * 1.1 * np.sin(np.deg2rad(theta2)) + center[1]
        
        con1 = ConnectionPatch(xyA=(x1, y1), coordsA=ax1.transData, xyB=(-1, 0.98), coordsB=ax1_detail.transAxes, color=theme_colors["connector"], lw=1)
        con2 = ConnectionPatch(xyA=(x2, y2), coordsA=ax1.transData, xyB=(2, 0.98), coordsB=ax1_detail.transAxes, color=theme_colors["connector"], lw=1)
        fig.add_artist(con1)
        fig.add_artist(con2)

    # 中心文字
    untracked_hours = max(0, 24 * 7 - total_hours)
    ax1.text(0, 0, f"Total\n{total_hours:.1f}h\nUntracked {untracked_hours:.1f}h", ha='center', va='center', fontsize=16, fontweight='bold', color=theme_colors["text"])

    # --- 右侧: 堆叠图 ---
    ax2 = fig.add_subplot(gs[:, 1])
    ax2.set_facecolor(theme_colors["panel_bg"])
    
    # 填充日期
    min_day = start_date
    all_days = pd.date_range(start=start_date, end=end_date, freq='D')
    weekly_df['DayDate'] = weekly_df['Start Date'].dt.normalize()
    daily_stats = weekly_df.groupby(['DayDate', 'Tags'])['Duration_Hours'].sum().unstack(fill_value=0)
    daily_stats = daily_stats.reindex(all_days, fill_value=0)
    daily_stats.index = daily_stats.index.strftime('%m-%d\n%a')
    
    present_tags = [t for t in all_tags if t in daily_stats.columns]
    daily_stats = daily_stats[present_tags]
    bar_colors = [color_map.get(t, '#B0B0B0') for t in present_tags]
    
    daily_stats.plot(kind='bar', stacked=True, ax=ax2, color=bar_colors, width=0.6, edgecolor='white', legend=False)
    
    # 堆叠图数值
    for container in ax2.containers:
        labels = [f"{v:.1f}h" if v >= 0.5 else "" for v in container.datavalues]
        label_texts = ax2.bar_label(container, labels=labels, label_type='center', fontsize=9)
        for text_obj, patch in zip(label_texts, container.patches):
            text_obj.set_color(theme_colors["label_light"] if _is_dark(patch.get_facecolor()) else theme_colors["label_dark"])

    # 美化右侧
    ax2.set_ylim(0, 24)
    ax2.grid(axis='y', linestyle='--', alpha=0.3, color=theme_colors["grid"])
    ax2.set_xlabel("")
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    plt.xticks(rotation=0, fontsize=11, color=theme_colors["text_muted"])
    ax2.tick_params(axis='y', colors=theme_colors["text_muted"])

    plt.tight_layout(rect=[0, 0, 1, 0.9])
    return fig


if __name__ == "__main__":
    # ================= 网页交互逻辑 =================

    # 1. 侧边栏：文件上传
    with st.sidebar:
        st.header("1. Data")
        uploaded_file = st.file_uploader("Upload Dida-backup.csv", type=['csv'])
        
        st.header("2. Date")
        # 默认为今天
        default_date = datetime.now().date()
        if 'target_date' not in st.session_state:
            st.session_state.target_date = default_date

        col_prev, col_today, col_next = st.columns(3)
        with col_prev:
            if st.button("Prev week"):
                st.session_state.target_date = st.session_state.target_date - timedelta(days=7)
        with col_today:
            if st.button("This week"):
                st.session_state.target_date = default_date
        with col_next:
            if st.button("Next week"):
                st.session_state.target_date = st.session_state.target_date + timedelta(days=7)

        target_date = st.date_input("Select a date", st.session_state.target_date)
        st.session_state.target_date = target_date

        st.header("3. Theme")
        theme = st.selectbox("Theme", ["Dark", "Light"], index=0)

    if 'target_date' in st.session_state:
        idx = (st.session_state.target_date.weekday() + 1) % 7
        start_of_week = st.session_state.target_date - timedelta(days=idx)
        end_of_week = start_of_week + timedelta(days=6)
        title_range = f"{start_of_week.strftime('%Y-%m-%d')} - {end_of_week.strftime('%Y-%m-%d')}"
        st.markdown(f"<h2 style='margin-bottom:0.2rem;'>📊 Dida Weekly Report {title_range}</h2>", unsafe_allow_html=True)
    else:
        st.markdown("<h2 style='margin-bottom:0.2rem;'>📊 Dida Weekly Report</h2>", unsafe_allow_html=True)

    # 2. 主界面逻辑
    if uploaded_file is not None:
        # 处理数据
        df = process_data(uploaded_file)
        
        # 计算周数据
        df_week, start_date, end_date = get_weekly_data(df, target_date)

        # Sidebar filters (require data)
        with st.sidebar:
            st.header("4. Tag Filters")
            tag_options = sorted(df_week['Tags'].dropna().astype(str).unique())
            include_tags = st.multiselect("Include tags", tag_options, default=tag_options)
            exclude_tags = st.multiselect("Exclude tags", tag_options, default=[])

        if include_tags:
            include_set = {t.strip().lower() for t in include_tags}
            exclude_set = {t.strip().lower() for t in exclude_tags}
            tag_norm = df_week['Tags'].astype(str).str.strip().str.lower()
            df_week = df_week[tag_norm.isin(include_set) & (~tag_norm.isin(exclude_set))]
        
        # 显示结果
        if not df_week.empty:
            # 生成图表
            fig = visualize_stats(df_week, start_date, end_date, theme)
            if fig:
                # 在 Streamlit 中显示 Matplotlib 图表
                st.pyplot(fig, width='stretch')

                import io
                buf = io.BytesIO()
                fig.savefig(buf, format="png", dpi=200, bbox_inches="tight", facecolor=fig.get_facecolor())
                st.download_button(
                    "Download chart (PNG)",
                    data=buf.getvalue(),
                    file_name=f"dida-weekly-{start_date.strftime('%Y-%m-%d')}.png",
                    mime="image/png"
                )

                total_hours = df_week['Duration_Hours'].sum()
                avg_per_day = total_hours / 7.0
                top_tags = (df_week.groupby('Tags')['Duration_Hours'].sum()
                            .sort_values(ascending=False)
                            .head(3)
                            .index.tolist())

                col_a, col_b, col_c = st.columns(3)
                col_a.metric("Total hours", f"{total_hours:.1f}h")
                col_b.metric("Avg per day", f"{avg_per_day:.1f}h")
                col_c.metric("Top tags", ", ".join(top_tags) if top_tags else "-")
            else:
                st.warning("No data found for this week.")
                
            # 额外：显示数据表格，方便核对
            with st.expander("Show data table"):
                st.dataframe(df_week[['Title', 'Tags', 'Start Date', 'Duration_Hours']].sort_values('Start Date'))
        else:
            st.info(f"No tasks between {start_date.date()} and {end_date.date()}.")
            
    else:
        st.info("Upload your Dida/TickTick CSV backup from the sidebar.")