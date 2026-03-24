import streamlit as st

# 设置页面标题和图标
st.set_page_config(
    page_title="无人机航线规划与监控系统",
    page_icon="🚀",
    layout="wide"
)

# --- 1. 创建导航栏 ---
# 使用 st.navigation 创建一个侧边栏导航
# pages 参数接受一个列表，列表中的每个元素代表一个页面
nav = st.navigation([
    st.Page("pages/航线规划.py", title="航线规划", icon="🗺️"),
    st.Page("pages/飞行监控.py", title="飞行监控", icon="📡"),
])

# --- 2. 运行所选页面 ---
# nav.run() 会根据用户在侧边栏的选择，运行对应的页面代码
nav.run()
