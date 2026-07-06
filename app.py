import os
import signal
import time
import streamlit as st
import streamlit.components.v1 as components

# ==============================
# 1. 页面基本配置
# ==============================
st.set_page_config(
    page_title="lzy Timer",
    page_icon="⏱️",
    layout="centered",
)

# 【极简主义 CSS】
st.markdown("""
<style>
    /* 1. 隐藏 Streamlit 官方所有的彩条和装饰线 */
    [data-testid="stDecoration"], .stDecoration, header {
        display: none !important;
    }
    
    /* 2. 强制全局纯黑科技背景 */
    .stApp, [data-testid="stHeader"], .main {
        background-color: #121214 !important;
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
        padding-top: 3.5rem !important;
        padding-bottom: 1rem !important;
    }

    /* 标题样式 */
    .app-title {
        text-align: center; 
        color: #ffffff !important;
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-weight: 800;
        letter-spacing: 4px;
        line-height: 1.2;
        margin-top: 0px;
        margin-bottom: 30px;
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
        font-size: 70px !important;
        font-weight: 700;
        color: #00ffc8 !important;
        margin: 15px 0 !important;
        text-shadow: 0 0 25px rgba(0, 255, 200, 0.3);
    }
    
    /* 时间后面的小单位样式 */
    .time-unit {
        font-size: 20px !important;
        color: #707585 !important;
        letter-spacing: 1px;
        margin-left: 10px;
        text-shadow: none !important;
        text-transform: none;
    }
    
    /* 文字状态标签 */
    .time-label {
        font-size: 13px;
        color: #707585;
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    /* 按钮居中微调容器 */
    .btn-box {
        max-width: 340px !important;
        margin: 0 auto !important;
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
    st.markdown('<div class="time-label" style="color:#707585;">Total Time</div>', unsafe_allow_html=True)

# 【核心优化 1】将数字格式化改为 :.3f，完美显示三位小数
st.markdown(f'<div class="big-time">{st.session_state.elapsed_time:.3f}<span class="time-unit">min</span></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.write("")

# --- 按钮控制区域 ---
st.markdown('<div class="btn-box">', unsafe_allow_html=True)
ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([2, 2, 1])

with ctrl_col1:
    if not st.session_state.running:
        if st.button("▶ Start", key="start", type="primary", use_container_width=True):
            st.session_state.start_time = time.time()
            st.session_state.elapsed_time = 0.0
            st.session_state.running = True
            st.rerun()
    else:
        if st.button("⏹ Stop", key="stop", use_container_width=True):
            st.session_state.elapsed_time = (time.time() - st.session_state.start_time) / 60
            st.session_state.start_time = None
            st.session_state.running = False
            st.rerun()

with ctrl_col2:
    if st.button("↺ Reset", key="reset", use_container_width=True):
        st.session_state.start_time = None
        st.session_state.elapsed_time = 0.0
        st.session_state.running = False
        st.rerun()

with ctrl_col3:
    exit_btn = st.button("✕", key="exit", help="Quit & Close", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)


# ==============================
# 4. 退出逻辑与动态刷新引擎
# ==============================
if exit_btn:
    st.write("Exiting...")
    components.html(
        """
        <script>
            window.opener = null;
            window.open('', '_self');
            window.close();
            document.open();
            document.write('<div style="text-align:center; padding-top:20%; font-family:sans-serif; background-color:#121214; height:100vh;"><h1 style="color:#ff4b4b; margin:0;">CLOSED</h1><p style="color:#707585;">Please close this tab manually.</p></div>');
            document.close();
        </script>
        """,
        height=0,
    )
    time.sleep(0.5)
    os.kill(os.getpid(), signal.SIGINT)

# 【核心优化 2】刷新率调整：等待时间改为 0.2 秒（即 200ms 刷新一次），降低 CPU 占用，依然保持流畅
if st.session_state.running:
    time.sleep(0.2)
    st.rerun()
