import streamlit as st

# --- 页面设置 ---
# st.title("飞行监控")

# --- 1. 导航提示 ---
st.info("这是“飞行监控”页面。在这里可以显示无人机的心跳包数据、实时状态等。")

# --- 2. 模拟的心跳包显示区域 ---
st.subheader("📡 心跳包数据")
# 这里可以使用 st.dataframe 或 st.json 来显示实时数据
st.code('''
{
    "无人机ID": "Drone_001",
    "状态": "飞行中",
    "经度": 118.75012,
    "纬度": 32.23345,
    "高度": 52.3,
    "速度": 15.6
}
''', language='json')

# --- 3. 系统状态 ---
st.subheader("📊 系统状态")
# 使用 st.metric 来显示关键指标
col1, col2, col3 = st.columns(3)
col1.metric("信号强度", "95%", "+2%")
col2.metric("电量", "85%", "-5%")
col3.metric("GPS 卫星数", "18", "正常")")
