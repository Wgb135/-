# app.py - 元素人格测试仪
import streamlit as st
import math
import time  # 用于模拟加载延迟

# ========== 页面配置 ==========
# 必须在所有Streamlit组件之前调用
st.set_page_config(page_title="元素人格测试仪", page_icon="🔮", layout="centered")

# ========== 元素模板库 ==========
# 键=称号，值=[火,水,风,土]四维坐标，用于人格匹配
element_profiles = {
    "🔥 烈焰炼金术士": [28, 5, 5, 2],
    "💧 潮汐观察者": [3, 27, 6, 4],
    "🌪️ 疾风游侠": [6, 4, 28, 2],
    "🪨 大地守卫者": [4, 3, 5, 28],
    "⚡ 惊雷审判官": [20, 5, 20, 0],
    "🌸 森语治愈师": [2, 15, 8, 15]
}

# 元素描述字典，对应每个称号的性格描述
element_descs = {
    "🔥 烈焰炼金术士": "你行动力极强，想到就做，是团队里的冲锋者。性格直爽热情，永远充满能量。",
    "💧 潮汐观察者": "你心思细腻敏感，善于观察细节，能敏锐感知他人情绪。做事沉稳有耐心。",
    "🌪️ 疾风游侠": "你脑洞大开，创意无限，总能想出别人想不到的点子。灵活多变，讨厌束缚。",
    "🪨 大地守卫者": "你稳重可靠，抗压能力强，是团队里的定海神针。做事踏实认真，值得信赖。",
    "⚡ 惊雷审判官": "你雷厉风行，气场强大，做事果断坚决。有很强的领导力和决断力。",
    "🌸 森语治愈师": "你温柔善良，共情能力强，总能给身边的人带来温暖。擅长倾听和安慰他人。"
}

# ========== 状态初始化 ==========
# 使用session_state持久化存储分数，避免页面刷新丢失数据
if 'fire_score' not in st.session_state:
    st.session_state.fire_score = 0  # 火元素：行动力
if 'water_score' not in st.session_state:
    st.session_state.water_score = 0  # 水元素：感知力
if 'wind_score' not in st.session_state:
    st.session_state.wind_score = 0  # 风元素：创造力
if 'earth_score' not in st.session_state:
    st.session_state.earth_score = 0  # 土元素：稳定力

# ========== 页面标题区域 ==========
st.title("🔮 赛博炼金术士：元素适性评估仪")
st.caption("回答以下问题，看看你的灵魂与哪种元素产生最强共鸣")
st.divider()

# ========== 用户输入区域 ==========
# 姓名输入（带默认值）
name = st.text_input("请输入你的代号：", value="见习炼金术士")

# 添加间距
st.write("")

# ========== 题目区域 ==========
# 使用expander折叠题目区域，保持页面整洁
with st.expander("📝 开始测试", expanded=True):
    q1 = st.radio(
        "1. 遇到突发危机时，你的第一反应是：",
        ["立刻行动解决问题", "先冷静分析原因", "寻找新的解决思路", "稳住大家的情绪"],
        key="q1"
    )
    
    # 题目之间添加间距
    st.write("")
    
    q2 = st.radio(
        "2. 团队合作中，你更擅长：",
        ["带头推进任务", "观察细节补漏", "提出创意点子", "协调人际关系"],
        key="q2"
    )
    
    st.write("")
    
    q3 = st.radio(
        "3. 学习新东西时，你更喜欢：",
        ["边做边学", "先看完整教程", "尝试不同方法", "和别人一起讨论"],
        key="q3"
    )

# 添加间距
st.write("")
st.write("")

# ========== 提交按钮 ==========
if st.button("✨ 开始元素探测", type="primary"):
    # 重置分数（每次测试重新计算）
    st.session_state.fire_score = 0
    st.session_state.water_score = 0
    st.session_state.wind_score = 0
    st.session_state.earth_score = 0
    
    # ========== 计分逻辑 ==========
    # 根据用户选择给对应元素加分
    if q1 == "立刻行动解决问题":
        st.session_state.fire_score += 10
    elif q1 == "先冷静分析原因":
        st.session_state.water_score += 10
    elif q1 == "寻找新的解决思路":
        st.session_state.wind_score += 10
    else:
        st.session_state.earth_score += 10
    
    if q2 == "带头推进任务":
        st.session_state.fire_score += 10
    elif q2 == "观察细节补漏":
        st.session_state.water_score += 10
    elif q2 == "提出创意点子":
        st.session_state.wind_score += 10
    else:
        st.session_state.earth_score += 10
    
    if q3 == "边做边学":
        st.session_state.fire_score += 10
    elif q3 == "先看完整教程":
        st.session_state.water_score += 10
    elif q3 == "尝试不同方法":
        st.session_state.wind_score += 10
    else:
        st.session_state.earth_score += 10
    
    # ========== 加载动画 ==========
    # 模拟"水晶球探测中"的加载效果
    with st.spinner("🔮 水晶球探测中..."):
        time.sleep(2)  # 模拟2秒探测时间
        
        # ========== 匹配算法 ==========
        # 将用户分数打包成四维坐标
        user_coords = [st.session_state.fire_score, st.session_state.water_score, st.session_state.wind_score, st.session_state.earth_score]
        
        # 打擂台法：遍历所有模板找到最匹配的人格
        min_distance = 999999.0  # 初始化最小距离
        best_match = ""
        best_desc = ""
        
        for profile_name, coords in element_profiles.items():
            # 使用四维欧氏距离公式计算相似度
            distance = math.sqrt(
                (user_coords[0] - coords[0])**2 +
                (user_coords[1] - coords[1])**2 +
                (user_coords[2] - coords[2])**2 +
                (user_coords[3] - coords[3])**2
            )
            
            # 更新最优匹配
            if distance < min_distance:
                min_distance = distance
                best_match = profile_name
                best_desc = element_descs[profile_name]
    
    # ========== 结果展示区域 ==========
    st.divider()
    st.balloons()  # 庆祝动画
    
    # 属性分数展示卡片
    with st.container():
        st.subheader("📊 你的元素属性")
        st.markdown(
            f"""
            <div style="display: flex; gap: 20px; flex-wrap: wrap;">
                <div style="background: #fff5f5; padding: 15px; border-radius: 10px; text-align: center;">
                    <div style="font-size: 24px;">🔥</div>
                    <div style="font-weight: bold;">火</div>
                    <div style="font-size: 20px; color: #ef4444;">{st.session_state.fire_score}</div>
                </div>
                <div style="background: #eff6ff; padding: 15px; border-radius: 10px; text-align: center;">
                    <div style="font-size: 24px;">💧</div>
                    <div style="font-weight: bold;">水</div>
                    <div style="font-size: 20px; color: #3b82f6;">{st.session_state.water_score}</div>
                </div>
                <div style="background: #f0fdf4; padding: 15px; border-radius: 10px; text-align: center;">
                    <div style="font-size: 24px;">🌪️</div>
                    <div style="font-weight: bold;">风</div>
                    <div style="font-size: 20px; color: #22c55e;">{st.session_state.wind_score}</div>
                </div>
                <div style="background: #fef3c7; padding: 15px; border-radius: 10px; text-align: center;">
                    <div style="font-size: 24px;">🪨</div>
                    <div style="font-weight: bold;">土</div>
                    <div style="font-size: 20px; color: #f59e0b;">{st.session_state.earth_score}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # 人格匹配结果
    st.divider()
    st.subheader("🎯 你的元素人格")
    st.success(f"🎉 {name}，你的元素身份是：{best_match}")
    st.info(best_desc)
    st.caption(f"🔍 匹配相似度：{100 - min_distance:.1f}%")