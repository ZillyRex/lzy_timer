import time
import streamlit as st

# ==============================
# 1. 页面基本配置
# ==============================
st.set_page_config(
    page_title="简约科技计时器",
    page_icon="⏱️",
    layout="centered",
)

# 【跨平台极致对比度 CSS】
st.markdown("""
<style>
    /* 1. 隐藏 Streamlit 官方所有的彩条和装饰线 */
    [data-testid="stDecoration"], .stDecoration, header {
        display: none !important;
    }
    
    /* 2. 强制全局纯黑科技背景 */
    .stApp, [data-testid="stHeader"], .main {
        background-color: #000000 !important; /* 升级为纯黑 #000，提供极限对比度 */
    }
    
    /* 3. 移除多余的组件间距和留白 */
    [data-testid="stVerticalBlock"] {
        gap: 0rem !important;
    }
    div[data-testid="stVerticalBlock"] > div {
        border: none !important;
        box-shadow: none !important;
        background: transparent !important;
    }
    hr {
        display: none !important;
    }
    .main .block-container {
        padding-top: 4rem !important;
        padding-bottom: 1rem !important;
    }

    /* 标题样式 */
    .app-title {
        text-align: center; 
        color: #ffffff !important;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-weight: 800;
        letter-spacing: 5px;
        line-height: 1.2;
        margin-top: 0px;
        margin-bottom: 35px;
    }

    /* 计时核心区域 */
    .timer-display-box {
        text-align: center !important;
        max-width: 400px !important;
        margin: 0 auto !important; 
    }
    
    /* 简约的大数字 + 单位显示 */
    .big-time {
        font-family: 'Monaco', 'Courier New', monospace;
        font-size: 75px !important; /* 手机端微调放大 */
        font-weight: 700;
        color: #00ffc8 !important;
        margin: 15px 0 !important;
        text-shadow: 0 0 30px rgba(0, 255, 200, 0.4); /* 增强发光，提升暗色下可读性 */
    }
    
    /* 时间后面的小单位样式 */
    .time-unit {
        font-size: 22px !important;
        color: #a0a5b5 !important; /* 提高单位文字亮度，确保手机可见 */
        letter-spacing: 1px;
        margin-left: 10px;
        text-shadow: none !important;
        text-transform: none;
    }
    
    /* 文字状态标签 */
    .time-label {
        font-size: 14px;
        color: #a0a5b5; /* 提高状态文字对比度 */
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    /* 按钮外层居中容器 */
    .btn-box {
        max-width: 340px !important;
        margin: 0 auto !important;
    }

    /* =========================================
       【跨平台高对比度无符号按钮全新设计】
       ========================================= */
    
    /* 全局按钮核心样式 */
    div[data-testid="stButton"] button {
        transition: all 0.2s ease-in-out !important;
        border-radius: 14px !important;     /* 更圆润的现代感圆角 */
        font-size: 16px !important;         /* 放大字号，手机更易读 */
        font-weight: 700 !important;         /* 文本加粗提升对比 */
        height: 50px !important;             /* 完美适配手机端大拇指触控的高度 */
        letter-spacing: 2px !important;
        text-transform: uppercase !important; /* 英文自动大写，彰显高级感 */
    }

    /* A. 左侧主按钮（START / STOP）常态 */
    div[data-testid="stButton"] button[p-column-index="0"] {
        background-color: #16161a !important; /* 深夜黑灰色背景 */
        color: #00ffc8 !important;            /* 极高对比度的荧光青字 */
        border: 2px solid #00ffc8 !important; /* 实体亮色边框 */
    }
    /* 左侧主按钮激活与悬停（手机点击/鼠标悬停） */
    div[data-testid="stButton"] button[p-column-index="0"]:hover, 
    div[data-testid="stButton"] button[p-column-index="0"]:active {
        background-color: #00ffc8 !important; /* 色彩反转 */
        color: #000000 !important;            /* 变纯黑字 */
        box-shadow: 0 0 25px rgba(0, 255, 200, 0.5) !important;
    }

    /* B. 右侧次按钮（RESET）常态 */
    div[data-testid="stButton"] button[p-column-index="1"] {
        background-color: #16161a !important;
        color: #ffffff !important;            /* 高对比度纯白字 */
        border: 2px solid #ffffff !important; /* 实体纯白边框 */
    }
    /* 右侧次按钮激活与悬停（手机点击/鼠标悬停） */
    div[data-testid="stButton"] button[p-column-index="1"]:hover,
    div[data-testid="stButton"] button[p-column-index="1"]:active {
        background-color: #ffffff !important; /* 色彩反转 */
        color: #000000 !important;            /* 变纯黑字 */
        box-shadow: 0 0 25px rgba(255, 255, 255, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================
# 2. 状态管理
# ==============================
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "elapsed_time" not in st.session_state:
    st.session_state.elapsed_time = 0.0
if "running" not in st.session_state:
    st.session_state.running = False

# 如果应用处于“正在计时”状态，实时计算当前距离开始过去了多少分钟
if st.session_state.running and st.session_state.start_time is not None:
    st.session_state.elapsed_time = (time.time() - st.session_state.start_time) / 60

# ==============================
# 3. App 主界面
# ==============================
# 渲染标题
st.markdown('<h2 class="app-title">MINIMAL<br><span style="font-size:16px; color:#00ffc8; letter-spacing:6px;">TIMER</span></h2>', unsafe_allow_html=True)

# 渲染计时区域
st.markdown('<div class="timer-display-box">', unsafe_allow_html=True)

if not st.session_state.running and st.session_state.elapsed_time == 0.0:
    st.markdown('<div class="time-label">Ready to start</div>', unsafe_allow_html=True)
elif st.session_state.running:
    st.markdown('<div class="time-label" style="color:#00ffc8;">Counting...</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="time-label" style="color:#a0a5b5;">Total Time</div>', unsafe_allow_html=True)

st.markdown(f'<div class="big-time">{st.session_state.elapsed_time:.3f}<span class="time-unit">min</span></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.write("")

# --- 按钮控制区域 ---
st.markdown('<div class="btn-box">', unsafe_allow_html=True)
ctrl_col1, ctrl_col2 = st.columns([1, 1])

with ctrl_col1:
    if not st.session_state.running:
        # 纯文本按钮，无任何特殊符号，保障跨平台绝对对齐
        if st.button("Start", key="start", type="primary", use_container_width=True):
            st.session_state.start_time = time.time()
            st.session_state.elapsed_time = 0.0
            st.session_state.running = True
            st.rerun()
    else:
        if st.button("Stop", key="stop", use_container_width=True):
            st.session_state.elapsed_time = (time.time() - st.session_state.start_time) / 60
            st.session_state.start_time = None
            st.session_state.running = False
            st.rerun()

with ctrl_col2:
    if st.button("Reset", key="reset", use_container_width=True):
        st.session_state.start_time = None
        st.session_state.elapsed_time = 0.0
        st.session_state.running = False
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)


# ==============================
# 4. 动态刷新引擎
# ==============================
if st.session_state.running:
    time.sleep(0.2)
    st.rerun()
