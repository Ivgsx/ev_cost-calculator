import streamlit as st

st.title("🚚 电动货车月度成本测算工具")
st.markdown("基于《运输与配送管理》课程成本测算方法")

# ===== 用户输入参数 =====
st.header("1. 车辆与运营参数")
vehicle_price = st.number_input("车辆购置价（元）", value=200000)
depreciation_years = st.number_input("折旧年限（年）", value=5)
driver_salary = st.number_input("司机月薪（元）", value=6000)
monthly_trips = st.number_input("月运行趟数", value=25)
one_way_km = st.number_input("单程里程（公里）", value=80, max_value=100)
load_rate = st.slider("平均装载率", 0.0, 1.0, 0.75)

rated_load_ton = st.number_input("核定载重（吨）", value=1.5)

st.header("2. 成本参数")
insurance_yearly = st.number_input("年保险费（元）", value=8000)
annual_inspection = st.number_input("年检费（元/年）", value=500)
gps_fee = st.number_input("GPS/平台费（元/年）", value=300)

electricity_price = st.number_input("电价（元/kWh）", value=1.2)
heavy_kwh_per_100km = st.number_input("重驶电耗（kWh/百公里）", value=25.0)
empty_kwh_per_100km = st.number_input("空驶电耗（kWh/百公里）", value=20.0)
toll_fee_per_km = st.number_input("路桥费（元/公里）", value=0.0)  # 假设城市内无高速费用
maintenance_per_km = st.number_input("维修保养（元/公里）", value=0.13)
tire_cost_per_km = st.number_input("轮胎摊销（元/公里）", value=0.016)
comm_fee_per_trip = st.number_input("通讯费（元/趟）", value=10.0)

# ===== 计算逻辑 =====
round_trip_km = one_way_km * 2
monthly_km = round_trip_km * monthly_trips

# 固定成本
monthly_depreciation = vehicle_price / depreciation_years / 12
monthly_insurance = insurance_yearly / 12
monthly_annual_inspection = annual_inspection / 12
monthly_gps = gps_fee / 12
fixed_cost = driver_salary + monthly_depreciation + monthly_insurance + monthly_annual_inspection + monthly_gps

# 变动成本
heavy_km = one_way_km * monthly_trips
empty_km = one_way_km * monthly_trips
electricity_cost = (heavy_km * heavy_kwh_per_100km / 100 + empty_km * empty_kwh_per_100km / 100) * electricity_price
toll_cost = monthly_km * toll_fee_per_km
maintenance_cost = monthly_km * (maintenance_per_km + tire_cost_per_km)
comm_cost = comm_fee_per_trip * monthly_trips
variable_cost = electricity_cost + toll_cost + maintenance_cost + comm_cost

total_cost = fixed_cost + variable_cost
cost_per_trip = total_cost / monthly_trips

# 单位成本：元/吨公里
ton_km = rated_load_ton * load_rate * one_way_km * monthly_trips
unit_cost = total_cost / ton_km if ton_km > 0 else 0

# ===== 输出结果 =====
st.header("📊 测算结果")
col1, col2, col3 = st.columns(3)
col1.metric("月固定成本", f"¥{fixed_cost:,.0f}")
col2.metric("月变动成本", f"¥{variable_cost:,.0f}")
col3.metric("月总成本", f"¥{total_cost:,.0f}")

st.metric("单趟总成本", f"¥{cost_per_trip:,.2f}")
st.metric("单位成本（元/吨公里）", f"¥{unit_cost:.4f}")

st.info("注：本模型参考课程柴油车成本测算逻辑，适用于短途（≤100km）电动货车自营场景。")
