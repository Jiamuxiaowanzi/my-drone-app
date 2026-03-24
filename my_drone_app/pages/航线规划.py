import streamlit as st
import leafmap.foliumap as leafmap

# --- 页面设置 ---
# 这个页面的标题会自动从 main.py 中的设置获取，但你也可以在这里单独设置
# st.title("航线规划")

# --- 1. 坐标系设置 ---
st.header("⚙️ 坐标系设置")
coordinate_system = st.radio(
    "选择输入坐标系",
    options=["WGS-84", "GCJ-02 (高德/百度)"],
    index=1,  # 默认选中 GCJ-02
)

# --- 2. 地图与点设置 ---
st.header("🗺️ 地图设置")

# 使用列布局，让地图和控制面板并排显示
col_map, col_panel = st.columns([3, 1])

with col_map:
    # --- 地图显示 ---
    # 这里使用 leafmap 库来显示卫星地图
    m = leafmap.Map(center=[32.233, 118.75], zoom=18, draw_control=False, measure_control=False)
    m.add_basemap("SATELLITE")

    # 在地图上添加一个标记（示例）
    # 你可以根据用户输入的坐标动态添加标记
    # m.add_marker([32.233, 118.75], popup="起点A")

    # 显示地图
    m.to_streamlit(height=600)

with col_panel:
    # --- 控制面板 ---
    st.subheader("控制面板")

    st.markdown("---")
    st.subheader("📍 起点 A")
    lat_a = st.number_input("纬度 A", value=32.23222, step=0.00001, format="%.5f")
    lon_a = st.number_input("经度 A", value=118.749, step=0.00001, format="%.5f")
    if st.button("✅ 设置A点"):
        st.success("起点 A 已设置")

    st.markdown("---")
    st.subheader("📍 终点 B")
    lat_b = st.number_input("纬度 B", value=32.2343, step=0.00001, format="%.5f")
    lon_b = st.number_input("经度 B", value=118.749, step=0.00001, format="%.5f")
    if st.button("✅ 设置B点"):
        st.success("终点 B 已设置")

    st.markdown("---")
    st.subheader("✈️ 飞行参数")
    flight_height = st.slider("设定飞行高度 (m)", 10, 100, 50)
    st.write(f"当前高度: **{flight_height}** 米")

# --- 3. 已添加的点列表 ---
st.header("📋 已添加的点")
# 这里可以展示一个表格或列表，显示用户添加的所有航点
st.write("暂无航点数据")
