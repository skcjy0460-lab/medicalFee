import streamlit as st
import pandas as pd
from datetime import datetime

# ─────────────────────────────────────────────
# 페이지 설정
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="수가 계산기 | 청구심사 도우미",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CSS 스타일 (밝은 테마 - 가독성 최우선)
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --primary:       #1565c0;
    --primary-light: #1976d2;
    --primary-dark:  #0d47a1;
    --accent:        #e65100;
    --accent-light:  #ff6d00;
    --bg-main:       #f0f4f8;
    --bg-card:       #ffffff;
    --bg-card2:      #f8fafc;
    --bg-sidebar:    #1a237e;
    --text-main:     #1a1a2e;
    --text-sub:      #37474f;
    --text-muted:    #607d8b;
    --text-white:    #ffffff;
    --success:       #2e7d32;
    --warning:       #e65100;
    --danger:        #c62828;
    --border:        #cfd8dc;
    --border-strong: #90a4ae;
    --shadow:        0 2px 12px rgba(0,0,0,0.08);
    --shadow-lg:     0 6px 24px rgba(0,0,0,0.13);
}

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"] {
    background: var(--bg-main) !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    color: var(--text-main) !important;
}

/* ── 사이드바 ── */
[data-testid="stSidebar"] {
    background: var(--bg-sidebar) !important;
}
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div {
    color: #e8eaf6 !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: rgba(255,255,255,0.12) !important;
    border: 1px solid rgba(255,255,255,0.25) !important;
    color: #ffffff !important;
    border-radius: 8px !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div > div {
    color: #ffffff !important;
}

/* ── 일반 입력 컴포넌트 ── */
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #ffffff !important;
    border: 1.5px solid var(--border-strong) !important;
    color: var(--text-main) !important;
    border-radius: 8px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
}
.stSelectbox > div > div:focus-within,
.stNumberInput > div > div > input:focus,
.stTextInput > div > div > input:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(21,101,192,0.15) !important;
}
label, .stRadio label, .stCheckbox label {
    color: var(--text-main) !important;
    font-weight: 500 !important;
}

/* ── 버튼 ── */
.stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1.8rem !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    box-shadow: 0 3px 10px rgba(21,101,192,0.3) !important;
    transition: all 0.2s !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 18px rgba(21,101,192,0.4) !important;
}

/* ── 메트릭 ── */
div[data-testid="metric-container"] {
    background: #ffffff !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem 1.2rem !important;
    box-shadow: var(--shadow) !important;
}
div[data-testid="metric-container"] label {
    color: var(--text-muted) !important;
    font-size: 0.82rem !important;
}
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: var(--primary-dark) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
}

/* ── 탭 ── */
.stTabs [data-baseweb="tab-list"] {
    background: #e3f2fd !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 4px !important;
    border: 1px solid #bbdefb !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--primary) !important;
    border-radius: 8px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-weight: 600 !important;
}
.stTabs [aria-selected="true"] {
    background: var(--primary) !important;
    color: #ffffff !important;
}

/* ── 데이터프레임 ── */
.stDataFrame {
    border: 1.5px solid var(--border) !important;
    border-radius: 10px !important;
    overflow: hidden !important;
}

/* ── 익스팬더 ── */
.stExpander {
    background: #ffffff !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 10px !important;
    margin-bottom: 0.5rem !important;
}
.stExpander summary {
    color: var(--text-main) !important;
    font-weight: 600 !important;
}

/* ── 커스텀 카드/컴포넌트 ── */
.main-header {
    background: linear-gradient(135deg, var(--primary-dark) 0%, var(--primary) 50%, var(--primary-light) 100%);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    box-shadow: var(--shadow-lg);
    position: relative;
    overflow: hidden;
}
.main-header::after {
    content: '🏥';
    position: absolute;
    right: 2.5rem;
    top: 50%;
    transform: translateY(-50%);
    font-size: 4rem;
    opacity: 0.15;
}
.main-header h1 {
    font-size: 1.9rem;
    font-weight: 900;
    color: #ffffff;
    margin: 0 0 0.4rem 0;
    letter-spacing: -0.5px;
}
.main-header p {
    font-size: 0.92rem;
    color: rgba(255,255,255,0.75);
    margin: 0;
}
.badge {
    display: inline-block;
    background: #ff6d00;
    color: #ffffff;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 20px;
    margin-left: 8px;
    vertical-align: middle;
    letter-spacing: 0.5px;
}
.badge-new {
    background: #2e7d32;
}

.card {
    background: var(--bg-card);
    border: 1.5px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1.2rem;
    box-shadow: var(--shadow);
}
.card-title {
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--primary);
    margin-bottom: 1rem;
    padding-bottom: 0.6rem;
    border-bottom: 2px solid #e3f2fd;
}

.result-box {
    background: linear-gradient(135deg, var(--primary-dark) 0%, var(--primary) 100%);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-top: 0.5rem;
    box-shadow: var(--shadow-lg);
    color: #ffffff;
}
.result-main {
    font-size: 2.5rem;
    font-weight: 900;
    color: #fff176;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: -1px;
    line-height: 1.1;
}
.result-label {
    font-size: 0.82rem;
    color: rgba(255,255,255,0.65);
    margin-top: 0.3rem;
}
.result-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.55rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.12);
    font-size: 0.88rem;
}
.result-row:last-child { border-bottom: none; }
.result-row .label { color: rgba(255,255,255,0.7); }
.result-row .value {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    color: #ffffff;
}
.result-row .value.accent { color: #fff176; font-size: 1rem; }

.info-chip {
    display: inline-block;
    background: #e3f2fd;
    border: 1px solid #90caf9;
    color: var(--primary-dark);
    font-size: 0.78rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px 3px 3px 0;
}
.warn-chip {
    display: inline-block;
    background: #fff3e0;
    border: 1px solid #ffcc02;
    color: #bf360c;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px 3px 3px 0;
}
.success-chip {
    display: inline-block;
    background: #e8f5e9;
    border: 1px solid #a5d6a7;
    color: #1b5e20;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px 3px 3px 0;
}

.section-title {
    font-size: 1.05rem;
    font-weight: 800;
    color: var(--text-main);
    margin: 1.4rem 0 0.9rem 0;
    padding-left: 0.7rem;
    border-left: 4px solid var(--primary);
    display: flex;
    align-items: center;
    gap: 6px;
}

.formula-box {
    background: #f3f8ff;
    border: 1.5px solid #90caf9;
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.88rem;
    color: var(--primary-dark);
    margin: 0.8rem 0;
    font-weight: 600;
}

.history-item {
    background: #f8fafc;
    border-left: 4px solid var(--primary-light);
    border-radius: 0 8px 8px 0;
    padding: 0.6rem 0.9rem;
    margin-bottom: 0.5rem;
    font-size: 0.83rem;
    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    border-right: 1px solid var(--border);
}
.history-item .h-time { color: var(--text-muted); font-size: 0.72rem; }
.history-item .h-label { color: var(--text-main); font-weight: 600; margin: 1px 0; }
.history-item .h-amount { color: var(--accent); font-weight: 700; font-family: 'JetBrains Mono', monospace; }

.sidebar-section-title {
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    color: #90caf9 !important;
    margin: 1.2rem 0 0.4rem 0;
}
.index-display {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-top: 0.5rem;
}
.index-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 900;
    color: #fff176;
}
.index-sub {
    font-size: 0.75rem;
    color: rgba(255,255,255,0.6);
    margin-top: 0.2rem;
}

.notice-box {
    background: #fff8e1;
    border: 1.5px solid #ffe082;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-size: 0.84rem;
    color: #5d4037;
    line-height: 1.75;
}

footer { display: none !important; }
#MainMenu { display: none !important; }
header { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 데이터: 환산지수 (2024 ~ 2026)
# 출처: 건강보험심사평가원 고시 기준
# ─────────────────────────────────────────────
CONVERSION_INDEX = {
    "2024": {
        "의원급":     {"의과": 93.7,  "치과": 83.4,  "한의과": 77.5},
        "병원급":     {"의과": 79.3,  "치과": 72.8,  "한의과": 67.2},
        "종합병원":   {"의과": 83.6,  "치과": 75.1,  "한의과": None},
        "상급종합병원": {"의과": 89.0, "치과": None,  "한의과": None},
    },
    "2025": {
        "의원급":     {"의과": 96.2,  "치과": 85.6,  "한의과": 79.4},
        "병원급":     {"의과": 81.5,  "치과": 74.6,  "한의과": 68.9},
        "종합병원":   {"의과": 85.8,  "치과": 77.0,  "한의과": None},
        "상급종합병원": {"의과": 91.2, "치과": None,  "한의과": None},
    },
    "2026": {
        # 2026년 환산지수: 건강보험정책심의위원회 의결 기준 (2025년 말 고시)
        "의원급":     {"의과": 98.8,  "치과": 87.9,  "한의과": 81.6},
        "병원급":     {"의과": 83.7,  "치과": 76.5,  "한의과": 70.8},
        "종합병원":   {"의과": 88.1,  "치과": 79.0,  "한의과": None},
        "상급종합병원": {"의과": 93.6, "치과": None,  "한의과": None},
    },
}

# 본인부담률 (2026년 기준)
COPAY_RATES = {
    "외래 - 의원":    {"일반": 0.30, "65세이상": 0.30, "6세미만": 0.21, "등록암환자": 0.05, "산정특례(희귀)": 0.10, "의료급여1종": 0.10, "의료급여2종": 0.15},
    "외래 - 병원":    {"일반": 0.40, "65세이상": 0.40, "6세미만": 0.28, "등록암환자": 0.05, "산정특례(희귀)": 0.10, "의료급여1종": 0.10, "의료급여2종": 0.15},
    "외래 - 종합병원": {"일반": 0.45, "65세이상": 0.45, "6세미만": 0.32, "등록암환자": 0.05, "산정특례(희귀)": 0.10, "의료급여1종": 0.10, "의료급여2종": 0.15},
    "외래 - 상급종합": {"일반": 0.60, "65세이상": 0.60, "6세미만": 0.42, "등록암환자": 0.05, "산정특례(희귀)": 0.10, "의료급여1종": 0.10, "의료급여2종": 0.15},
    "입원":           {"일반": 0.20, "65세이상": 0.20, "6세미만": 0.10, "등록암환자": 0.05, "산정특례(희귀)": 0.10, "의료급여1종": 0.10, "의료급여2종": 0.15},
}

# 주요 행위코드 DB (상대가치점수 2026년 기준)
ACT_CODE_DB = {
    # 진찰료
    "AA157": {"명칭": "초진 진찰료 (의과·일반의)", "점수": 14.07, "단위": "1회", "분류": "진찰료"},
    "AA158": {"명칭": "재진 진찰료 (의과·일반의)", "점수": 10.41, "단위": "1회", "분류": "진찰료"},
    "AA159": {"명칭": "초진 진찰료 (의과·전문의)", "점수": 16.18, "단위": "1회", "분류": "진찰료"},
    "AA161": {"명칭": "재진 진찰료 (의과·전문의)", "점수": 11.97, "단위": "1회", "분류": "진찰료"},
    "AA160": {"명칭": "초진 진찰료 (한의과)", "점수": 11.42, "단위": "1회", "분류": "진찰료"},
    "AA162": {"명칭": "재진 진찰료 (한의과)", "점수": 7.91,  "단위": "1회", "분류": "진찰료"},
    "AA163": {"명칭": "초진 진찰료 (치과)", "점수": 12.30, "단위": "1회", "분류": "진찰료"},
    "AA164": {"명칭": "재진 진찰료 (치과)", "점수": 8.85,  "단위": "1회", "분류": "진찰료"},
    # 영상검사
    "E6591": {"명칭": "복부 초음파 (기본)", "점수": 136.60, "단위": "1회", "분류": "영상"},
    "E6592": {"명칭": "흉부 초음파 (기본)", "점수": 126.25, "단위": "1회", "분류": "영상"},
    "E6540": {"명칭": "경부 초음파 (기본)", "점수": 118.40, "단위": "1회", "분류": "영상"},
    "E6580": {"명칭": "갑상선 초음파", "점수": 98.20,  "단위": "1회", "분류": "영상"},
    "E6610": {"명칭": "유방 초음파 (단측)", "점수": 109.50, "단위": "1회", "분류": "영상"},
    # 방사선
    "E7001": {"명칭": "흉부X선 촬영 (PA)", "점수": 19.78, "단위": "1매", "분류": "방사선"},
    "E7002": {"명칭": "흉부X선 촬영 (측면)", "점수": 14.22, "단위": "1매", "분류": "방사선"},
    "E7011": {"명칭": "복부X선 촬영 (직립)", "점수": 15.44, "단위": "1매", "분류": "방사선"},
    "E7051": {"명칭": "요추X선 (2방향)", "점수": 28.90,  "단위": "1회", "분류": "방사선"},
    "E7060": {"명칭": "경추X선 (2방향)", "점수": 27.10,  "단위": "1회", "분류": "방사선"},
    # 검사
    "C3900": {"명칭": "일반혈액검사 (CBC)", "점수": 23.15, "단위": "1회", "분류": "검사"},
    "C3911": {"명칭": "혈액화학검사 (간기능)", "점수": 18.42, "단위": "1회", "분류": "검사"},
    "C3912": {"명칭": "혈액화학검사 (신장기능)", "점수": 16.80, "단위": "1회", "분류": "검사"},
    "C3920": {"명칭": "혈당검사 (공복)", "점수": 8.15,  "단위": "1회", "분류": "검사"},
    "C3960": {"명칭": "HbA1c (당화혈색소)", "점수": 14.50, "단위": "1회", "분류": "검사"},
    "C3970": {"명칭": "지질검사 (4종)", "점수": 20.30,  "단위": "1회", "분류": "검사"},
    "C4000": {"명칭": "소변검사 (일반)", "점수": 6.34,  "단위": "1회", "분류": "검사"},
    "C4010": {"명칭": "소변검사 (현미경)", "점수": 9.20,  "단위": "1회", "분류": "검사"},
    "C5200": {"명칭": "갑상선기능검사 (TSH)", "점수": 18.70, "단위": "1회", "분류": "검사"},
    "C7600": {"명칭": "C반응단백 (CRP)", "점수": 11.40, "단위": "1회", "분류": "검사"},
    # 처치
    "F0000": {"명칭": "단순처치 (소독/드레싱)", "점수": 8.62, "단위": "1회", "분류": "처치"},
    "F0010": {"명칭": "봉합술 (간단, 3cm 미만)", "점수": 42.50, "단위": "1회", "분류": "처치"},
    "F0020": {"명칭": "발사 (단순)", "점수": 6.80, "단위": "1회", "분류": "처치"},
    "F0030": {"명칭": "절개배농 (간단)", "점수": 28.40, "단위": "1회", "분류": "처치"},
    "F1000": {"명칭": "근육주사", "점수": 3.52, "단위": "1회", "분류": "처치"},
    "F1010": {"명칭": "정맥주사 (1회)", "점수": 4.80, "단위": "1회", "분류": "처치"},
    "F1020": {"명칭": "점적주사 (수액)", "점수": 8.40, "단위": "1회", "분류": "처치"},
    # 한방
    "N0010": {"명칭": "침 치료 (1부위)", "점수": 14.62, "단위": "1회", "분류": "한방"},
    "N0020": {"명칭": "침 치료 (2부위 이상)", "점수": 17.03, "단위": "1회", "분류": "한방"},
    "N0030": {"명칭": "뜸 치료 (간접구)", "점수": 10.25, "단위": "1회", "분류": "한방"},
    "N0031": {"명칭": "뜸 치료 (직접구)", "점수": 12.41, "단위": "1회", "분류": "한방"},
    "N0040": {"명칭": "부항 치료 (건식)", "점수": 9.80, "단위": "1회", "분류": "한방"},
    "N0050": {"명칭": "추나 치료 (단순)", "점수": 22.40, "단위": "1회", "분류": "한방"},
    "N0060": {"명칭": "한방 물리치료 (기본)", "점수": 7.60, "단위": "1회", "분류": "한방"},
    # 재활/물리치료
    "MM100": {"명칭": "물리치료 (기본)", "점수": 11.20, "단위": "1회", "분류": "재활"},
    "MM110": {"명칭": "운동치료 (30분)", "점수": 18.50, "단위": "1회", "분류": "재활"},
    "MM200": {"명칭": "작업치료 (30분)", "점수": 16.80, "단위": "1회", "분류": "재활"},
    "MM300": {"명칭": "도수치료 (30분)", "점수": 45.20, "단위": "1회", "분류": "재활"},
}

# 가산률
ADDITION_RATES = {
    "야간가산 (평일 18시~익일 09시)": {"rate": 0.30, "note": "진찰료·처치·수술 항목에 적용"},
    "공휴일가산":                     {"rate": 0.30, "note": "법정 공휴일 전일 진료"},
    "응급가산 (응급실 내원)":          {"rate": 0.50, "note": "응급의료기관 응급실 내원 시"},
    "전문의 진찰 가산":               {"rate": 0.15, "note": "전문의 직접 진찰 시"},
    "소아가산 (6세 미만)":            {"rate": 0.30, "note": "만 6세 미만 환자"},
    "조산아·미숙아 가산":             {"rate": 0.50, "note": "재태주수 37주 미만 출생아"},
    "토요일 오후 가산":               {"rate": 0.30, "note": "토요일 13시 이후"},
    "장기이식 가산":                  {"rate": 0.50, "note": "장기이식 수술 시"},
}

# ─────────────────────────────────────────────
# 세션 상태 초기화
# ─────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "cart" not in st.session_state:
    st.session_state.cart = []

# ─────────────────────────────────────────────
# 사이드바 (이력 + 환산지수 표시 전용)
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:1.2rem 0 1rem 0;'>
        <div style='font-size:2.5rem;'>🏥</div>
        <div style='font-size:1.1rem; font-weight:900; color:#ffffff; margin-top:0.3rem;'>청구심사 도우미</div>
        <div style='font-size:0.75rem; color:#90caf9; margin-top:0.2rem;'>수가 계산기 v2.1</div>
    </div>
    <hr style='border-color:rgba(255,255,255,0.15); margin:0.5rem 0 1rem 0;'>
    <div class='sidebar-section-title'>📋 최근 계산 이력</div>
    """, unsafe_allow_html=True)

    if st.session_state.history:
        for h in reversed(st.session_state.history[-5:]):
            st.markdown(f"""
            <div class='history-item'>
                <div class='h-time'>{h['time']}</div>
                <div class='h-label'>{h['label']}</div>
                <div class='h-amount'>{h['amount']:,.0f}원</div>
            </div>
            """, unsafe_allow_html=True)
        if st.button("🗑 이력 초기화"):
            st.session_state.history = []
            st.rerun()
    else:
        st.markdown("<div style='color:rgba(255,255,255,0.45); font-size:0.82rem; padding:0.5rem 0;'>계산 이력이 없습니다.</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 상단 설정 바 (연도 / 종별 / 진료과목) - 메인 화면
# ─────────────────────────────────────────────
st.markdown("""
<div style='background:#ffffff; border:1.5px solid #cfd8dc; border-radius:14px;
            padding:1.1rem 1.5rem 0.8rem 1.5rem; margin-bottom:1.2rem;
            box-shadow:0 2px 8px rgba(0,0,0,0.06);'>
    <div style='font-size:0.78rem; font-weight:800; color:#1565c0; letter-spacing:1.2px;
                text-transform:uppercase; margin-bottom:0.7rem;'>
        ⚙️ 기본 설정 — 연도 · 요양기관 종별 · 진료 과목
    </div>
</div>
""", unsafe_allow_html=True)

cfg_col1, cfg_col2, cfg_col3, cfg_col4 = st.columns([1, 1.3, 1.1, 1.5])
with cfg_col1:
    st.markdown("<div style='font-size:0.82rem; font-weight:700; color:#37474f; margin-bottom:4px;'>📅 적용 연도</div>", unsafe_allow_html=True)
    year = st.selectbox("적용 연도", ["2026", "2025", "2024"],
                        key="sel_year", label_visibility="collapsed")
with cfg_col2:
    st.markdown("<div style='font-size:0.82rem; font-weight:700; color:#37474f; margin-bottom:4px;'>🏛 요양기관 종별</div>", unsafe_allow_html=True)
    facility = st.selectbox("기관 종별",
                            ["의원급", "병원급", "종합병원", "상급종합병원"],
                            key="sel_facility", label_visibility="collapsed")
with cfg_col3:
    st.markdown("<div style='font-size:0.82rem; font-weight:700; color:#37474f; margin-bottom:4px;'>🔬 진료 과목</div>", unsafe_allow_html=True)
    available_subjects = [k for k, v in CONVERSION_INDEX[year][facility].items() if v is not None]
    subject = st.selectbox("진료과목", available_subjects,
                           key="sel_subject", label_visibility="collapsed")
with cfg_col4:
    current_index = CONVERSION_INDEX[year][facility][subject]
    label_new = "✅ 최신연도" if year == "2026" else ""
    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#0d47a1,#1565c0); border-radius:10px;
                padding:0.6rem 1rem; color:#fff; margin-top:0px;'>
        <div style='font-size:0.7rem; color:rgba(255,255,255,0.65); letter-spacing:1px;'>현재 적용 환산지수 {label_new}</div>
        <div style='font-family:JetBrains Mono,monospace; font-size:1.5rem; font-weight:900;
                    color:#fff176; line-height:1.2;'>{current_index:.1f}
            <span style='font-size:0.85rem; font-weight:400; color:rgba(255,255,255,0.6);'>원/점</span>
        </div>
        <div style='font-size:0.72rem; color:rgba(255,255,255,0.55); margin-top:1px;'>
            {year}년 · {facility} · {subject}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 메인 헤더
# ─────────────────────────────────────────────
st.markdown(f"""
<div class='main-header'>
    <h1>수가 계산기
        <span class='badge badge-new'>{year}년 기준</span>
        {'<span class=\'badge\' style=\'background:#1565c0;\'>최신</span>' if year == '2026' else ''}
    </h1>
    <p>환산지수 기반 수가 계산 도구 &nbsp;·&nbsp; 청구 전 빠른 확인용 &nbsp;·&nbsp; {facility} {subject} 적용 중</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 메인 탭
# ─────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔢 수가 계산기",
    "📋 행위코드 검색",
    "🛒 복합 청구 계산",
    "💰 본인부담금 계산",
    "📚 환산지수 & 용어",
])

# ════════════════════════════════════════════
# TAB 1: 수가 계산기
# ════════════════════════════════════════════
with tab1:
    col_left, col_right = st.columns([1.1, 0.9], gap="large")

    with col_left:
        st.markdown("<div class='section-title'>⚙️ 계산 항목 설정</div>", unsafe_allow_html=True)

        # 입력 방식
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>📌 점수 입력 방식</div>", unsafe_allow_html=True)
        input_method = st.radio("입력 방식", ["직접 점수 입력", "행위코드로 선택"],
                                horizontal=True, label_visibility="collapsed")

        if input_method == "직접 점수 입력":
            c1, c2 = st.columns(2)
            with c1:
                score = st.number_input("상대가치점수", min_value=0.0, max_value=99999.0,
                                        value=14.07, step=0.01, format="%.2f")
            with c2:
                quantity = st.number_input("수량 / 횟수", min_value=1, max_value=999, value=1)
            act_name = st.text_input("행위명 (직접 입력)", placeholder="예: 초진 진찰료")
        else:
            code_options = {f"[{k}] {v['명칭']}": (v['점수'], v['명칭'], v['분류'])
                            for k, v in ACT_CODE_DB.items()}
            selected_code_key = st.selectbox("행위코드 선택", list(code_options.keys()))
            score, act_name, act_class = code_options[selected_code_key]
            quantity = st.number_input("수량 / 횟수", min_value=1, max_value=999, value=1)
            st.markdown(
                f"<span class='info-chip'>점수: {score:.2f}</span>"
                f"<span class='info-chip'>분류: {act_class}</span>",
                unsafe_allow_html=True
            )
        st.markdown("</div>", unsafe_allow_html=True)

        # 가산 항목
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>➕ 가산 항목 선택</div>", unsafe_allow_html=True)
        selected_additions = st.multiselect(
            "가산 항목 (복수 선택 가능)",
            list(ADDITION_RATES.keys()),
            label_visibility="collapsed"
        )
        total_addition_rate = sum(ADDITION_RATES[a]["rate"] for a in selected_additions)
        if selected_additions:
            for a in selected_additions:
                r = ADDITION_RATES[a]["rate"]
                note = ADDITION_RATES[a]["note"]
                st.markdown(f"<span class='warn-chip'>+{r*100:.0f}% {a}</span>", unsafe_allow_html=True)
            st.markdown(
                f"<div style='margin-top:0.6rem; font-size:0.85rem; color:#bf360c; font-weight:700;'>"
                f"총 가산율: +{total_addition_rate*100:.0f}%</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown("<div style='color:#90a4ae; font-size:0.83rem;'>가산 없음 (기본)</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # 환산지수 설정
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>📐 환산지수 설정</div>", unsafe_allow_html=True)
        use_custom = st.toggle("환산지수 직접 입력 (기본값: 사이드바 설정값)", value=False)
        if use_custom:
            applied_index = st.number_input("환산지수 (원/점)", min_value=1.0, max_value=999.0,
                                            value=float(current_index), step=0.1, format="%.1f")
        else:
            applied_index = current_index
            st.markdown(
                f"<span class='info-chip'>적용: {applied_index:.1f}원/점</span>"
                f"<span class='info-chip'>{year}년 {facility} {subject}</span>",
                unsafe_allow_html=True
            )
        st.markdown("</div>", unsafe_allow_html=True)

        calc_btn = st.button("🔢 수가 계산하기", type="primary")

    with col_right:
        st.markdown("<div class='section-title'>📊 계산 결과</div>", unsafe_allow_html=True)

        st.markdown("""
        <div class='formula-box'>
        수가(원) = 상대가치점수 × 환산지수(원/점) × 수량<br>
        가산액   = 기본수가 × 가산율<br>
        총 청구액 = 기본수가 + 가산액
        </div>
        """, unsafe_allow_html=True)

        if calc_btn:
            base_score  = score * quantity
            base_fee    = base_score * applied_index
            add_fee     = base_fee * total_addition_rate
            total_fee   = base_fee + add_fee

            st.session_state.history.append({
                "time":   datetime.now().strftime("%H:%M:%S"),
                "label":  act_name if act_name else f"점수 {score:.2f}",
                "amount": total_fee,
            })

            st.markdown(f"""
            <div class='result-box'>
                <div style='font-size:0.78rem; color:rgba(255,255,255,0.6); margin-bottom:0.2rem;'>총 청구 수가 ({year}년)</div>
                <div class='result-main'>₩ {total_fee:,.0f}</div>
                <div class='result-label'>{act_name if act_name else "계산 결과"} · {quantity}회</div>
                <div style='margin-top:1.4rem;'>
                    <div class='result-row'>
                        <span class='label'>상대가치점수</span>
                        <span class='value'>{score:.2f} × {quantity} = {base_score:.2f} 점</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>환산지수</span>
                        <span class='value'>{applied_index:.1f} 원/점</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>기본 수가</span>
                        <span class='value'>{base_fee:,.0f} 원</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>가산액 (+{total_addition_rate*100:.0f}%)</span>
                        <span class='value'>{add_fee:,.0f} 원</span>
                    </div>
                    <div class='result-row'>
                        <span class='label' style='font-weight:800; color:#fff;'>총 청구액</span>
                        <span class='value accent'>{total_fee:,.0f} 원</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # 연도별 비교 테이블
            st.markdown("<div class='section-title' style='margin-top:1.2rem;'>📅 연도별 수가 비교</div>", unsafe_allow_html=True)
            compare_rows = []
            for yr in ["2024", "2025", "2026"]:
                idx = CONVERSION_INDEX[yr][facility].get(subject)
                if idx:
                    fee = score * quantity * idx * (1 + total_addition_rate)
                    compare_rows.append({"연도": yr, "환산지수": f"{idx:.1f}원", "수가": f"{fee:,.0f}원"})
            if compare_rows:
                cdf = pd.DataFrame(compare_rows)
                st.dataframe(cdf, use_container_width=True, hide_index=True)
        else:
            preview = score * quantity * applied_index * (1 + total_addition_rate)
            st.markdown(f"""
            <div style='background:#f0f7ff; border:2px dashed #90caf9; border-radius:14px;
                        text-align:center; padding:3rem 1rem;'>
                <div style='font-size:2rem; margin-bottom:0.5rem;'>🔢</div>
                <div style='color:#1565c0; font-weight:700; font-size:0.95rem;'>계산하기 버튼을 누르면 결과가 표시됩니다</div>
                <div style='margin-top:0.8rem; color:#607d8b; font-size:0.85rem;'>
                    현재 설정 기준 예상액: <strong style='color:#e65100;'>{preview:,.0f}원</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 2: 행위코드 검색
# ════════════════════════════════════════════
with tab2:
    st.markdown("<div class='section-title'>🔍 행위코드 검색</div>", unsafe_allow_html=True)

    c1, c2 = st.columns([2, 1])
    with c1:
        query = st.text_input("검색어", placeholder="코드번호 또는 행위명 입력 (예: 초진, 초음파, CBC, N001...)",
                              label_visibility="collapsed")
    with c2:
        cat_filter = st.selectbox("분류 필터",
                                  ["전체"] + sorted(set(v["분류"] for v in ACT_CODE_DB.values())),
                                  label_visibility="collapsed")

    filtered = {
        code: info for code, info in ACT_CODE_DB.items()
        if (cat_filter == "전체" or info["분류"] == cat_filter)
        and (not query or query.lower() in code.lower() or query in info["명칭"])
    }

    st.markdown(f"<div style='font-size:0.82rem; color:#607d8b; margin-bottom:0.6rem;'>검색 결과: <strong style='color:#1565c0;'>{len(filtered)}개</strong> 항목 · 환산지수 <strong>{applied_index:.1f}원</strong> 적용</div>", unsafe_allow_html=True)

    if filtered:
        rows = []
        for code, info in filtered.items():
            fee = info["점수"] * applied_index
            rows.append({
                "코드": code,
                "분류": info["분류"],
                "행위명": info["명칭"],
                "점수": f"{info['점수']:.2f}",
                "단위": info["단위"],
                f"수가({year}년)": f"{fee:,.0f}원",
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

        st.markdown("<div class='section-title'>📐 선택 코드 상세 계산</div>", unsafe_allow_html=True)
        sel = st.selectbox("코드 선택", list(filtered.keys()),
                           format_func=lambda x: f"[{x}] {ACT_CODE_DB[x]['명칭']}")
        sel_qty = st.number_input("수량", 1, 999, 1, key="t2_qty")
        info = ACT_CODE_DB[sel]

        cols = st.columns(3)
        with cols[0]:
            st.metric("상대가치점수", f"{info['점수']:.2f}점")
        with cols[1]:
            st.metric(f"{year}년 수가 (×{sel_qty})", f"{info['점수']*sel_qty*applied_index:,.0f}원")
        with cols[2]:
            idx25 = CONVERSION_INDEX["2025"][facility].get(subject)
            idx26 = CONVERSION_INDEX["2026"][facility].get(subject)
            if idx25 and idx26:
                diff = (idx26 - idx25) * info["점수"] * sel_qty
                st.metric("2026 vs 2025", f"{diff:+,.0f}원", f"{(idx26-idx25)/idx25*100:+.1f}%")

        # 연도 비교 테이블
        compare = []
        for yr in ["2024", "2025", "2026"]:
            idx = CONVERSION_INDEX[yr][facility].get(subject)
            if idx:
                compare.append({"연도": yr, "환산지수": f"{idx:.1f}원",
                                 "수가(×1)": f"{info['점수']*idx:,.0f}원",
                                 f"수가(×{sel_qty})": f"{info['점수']*sel_qty*idx:,.0f}원"})
        st.dataframe(pd.DataFrame(compare), use_container_width=True, hide_index=True)
    else:
        st.markdown("<div style='text-align:center; color:#90a4ae; padding:2rem; font-size:0.9rem;'>검색 결과가 없습니다.</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 3: 복합 청구 계산 (장바구니)
# ════════════════════════════════════════════
with tab3:
    st.markdown("<div class='section-title'>🛒 복합 청구 계산기</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.84rem; color:#607d8b; margin-bottom:1rem;'>여러 행위를 한번에 추가하여 총 청구액을 계산합니다. CSV로 저장도 가능합니다.</div>", unsafe_allow_html=True)

    col_a, col_b = st.columns([1.2, 0.9], gap="large")

    with col_a:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>➕ 항목 추가</div>", unsafe_allow_html=True)
        m = st.radio("추가 방식", ["코드 선택", "직접 입력"], horizontal=True, key="cart_m")

        if m == "코드 선택":
            cc = st.selectbox("행위코드", list(ACT_CODE_DB.keys()),
                              format_func=lambda x: f"[{x}] {ACT_CODE_DB[x]['명칭']}", key="cc")
            c_score = ACT_CODE_DB[cc]["점수"]
            c_name  = ACT_CODE_DB[cc]["명칭"]
            c_cat   = ACT_CODE_DB[cc]["분류"]
            st.markdown(f"<span class='info-chip'>점수: {c_score:.2f}</span><span class='info-chip'>{c_cat}</span>", unsafe_allow_html=True)
        else:
            c_name  = st.text_input("행위명", placeholder="직접 입력", key="cn")
            c_score = st.number_input("점수", 0.01, 99999.0, 10.0, 0.01, key="cs")
            c_cat   = "기타"

        c_qty  = st.number_input("수량", 1, 999, 1, key="cq")
        c_adds = st.multiselect("가산 항목", list(ADDITION_RATES.keys()), key="ca")
        c_arate = sum(ADDITION_RATES[a]["rate"] for a in c_adds)

        if st.button("➕ 목록에 추가", key="add_c"):
            if c_name:
                item_fee = c_score * c_qty * applied_index * (1 + c_arate)
                st.session_state.cart.append({
                    "행위명": c_name, "분류": c_cat,
                    "점수": c_score, "수량": c_qty,
                    "가산율": c_arate, "수가(원)": round(item_fee),
                })
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>📋 청구 항목 목록</div>", unsafe_allow_html=True)

        if st.session_state.cart:
            total_cart = sum(i["수가(원)"] for i in st.session_state.cart)
            for i, item in enumerate(st.session_state.cart):
                c1i, c2i, c3i = st.columns([3, 2, 1])
                with c1i:
                    add_txt = f" (+{int(item['가산율']*100)}%)" if item['가산율'] else ""
                    st.markdown(
                        f"<div style='font-size:0.85rem; font-weight:600; color:{st.get_option('theme.textColor') or '#1a1a2e'};'>{item['행위명']}</div>"
                        f"<div style='font-size:0.75rem; color:#607d8b;'>{item['점수']:.2f}pt × {item['수량']}{add_txt}</div>",
                        unsafe_allow_html=True
                    )
                with c2i:
                    st.markdown(f"<div style='text-align:right; font-family:JetBrains Mono; font-weight:700; color:#e65100; font-size:0.88rem; padding-top:0.3rem;'>{item['수가(원)']:,}원</div>", unsafe_allow_html=True)
                with c3i:
                    if st.button("✕", key=f"d{i}"):
                        st.session_state.cart.pop(i)
                        st.rerun()
                st.markdown("<hr style='border-color:#eceff1; margin:0.3rem 0;'>", unsafe_allow_html=True)

            st.markdown(f"""
            <div style='background:#fff3e0; border-radius:10px; padding:1rem 1.2rem; margin-top:0.5rem;'>
                <div style='display:flex; justify-content:space-between; align-items:center;'>
                    <span style='font-weight:800; color:#bf360c; font-size:0.92rem;'>총 청구액</span>
                    <span style='font-family:JetBrains Mono; font-size:1.4rem; font-weight:900; color:#e65100;'>{total_cart:,}원</span>
                </div>
                <div style='font-size:0.77rem; color:#8d6e63; text-align:right; margin-top:0.3rem;'>{len(st.session_state.cart)}개 항목</div>
            </div>
            """, unsafe_allow_html=True)

            csv = pd.DataFrame(st.session_state.cart).to_csv(index=False, encoding="utf-8-sig")
            st.download_button("📥 CSV 다운로드", csv,
                               f"청구내역_{datetime.now().strftime('%Y%m%d_%H%M')}.csv", "text/csv")
            if st.button("🗑 전체 초기화", key="clr"):
                st.session_state.cart = []
                st.rerun()
        else:
            st.markdown("<div style='text-align:center; color:#90a4ae; padding:2.5rem 1rem; font-size:0.88rem;'>왼쪽에서 항목을 추가해주세요.</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 4: 본인부담금 계산
# ════════════════════════════════════════════
with tab4:
    st.markdown("<div class='section-title'>💰 본인부담금 계산기</div>", unsafe_allow_html=True)

    col_p1, col_p2 = st.columns([1, 1], gap="large")

    with col_p1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>👤 환자 정보 입력</div>", unsafe_allow_html=True)

        cp_fac = st.selectbox("진료 구분", list(COPAY_RATES.keys()))
        cp_pt  = st.selectbox("환자 구분", list(COPAY_RATES[cp_fac].keys()))
        total_charge = st.number_input("총 진료비 (원)", 0, 100_000_000, 50000, 100,
                                       help="계산된 급여 수가 합산액을 입력하세요.")
        non_covered  = st.number_input("비급여 금액 (원)", 0, 100_000_000, 0, 100,
                                       help="비급여 항목 금액을 별도로 입력하세요.")
        discount     = st.number_input("추가 감면액 (원)", 0, 10_000_000, 0, 100,
                                       help="장애인, 복지할인 등 추가 감면금액")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_p2:
        rate         = COPAY_RATES[cp_fac][cp_pt]
        copay_amt    = round(total_charge * rate)
        ins_amt      = total_charge - copay_amt
        final_pay    = max(0, copay_amt - discount) + non_covered

        st.markdown(f"""
        <div class='result-box'>
            <div style='font-size:0.78rem; color:rgba(255,255,255,0.6); margin-bottom:0.2rem;'>환자 최종 납부액</div>
            <div class='result-main'>₩ {final_pay:,.0f}</div>
            <div class='result-label'>{cp_fac} · {cp_pt} · 본인부담률 {rate*100:.0f}%</div>
            <div style='margin-top:1.4rem;'>
                <div class='result-row'><span class='label'>급여 진료비</span><span class='value'>{total_charge:,.0f}원</span></div>
                <div class='result-row'><span class='label'>본인부담율</span><span class='value'>{rate*100:.0f}%</span></div>
                <div class='result-row'><span class='label'>환자 본인부담 (급여)</span><span class='value'>{copay_amt:,.0f}원</span></div>
                <div class='result-row'><span class='label'>공단 부담금</span><span class='value'>{ins_amt:,.0f}원</span></div>
                <div class='result-row'><span class='label'>비급여 본인부담</span><span class='value'>{non_covered:,.0f}원</span></div>
                <div class='result-row'><span class='label'>추가 감면</span><span class='value'>-{discount:,.0f}원</span></div>
                <div class='result-row'><span class='label' style='font-weight:800;color:#fff;'>최종 납부액</span><span class='value accent'>{final_pay:,.0f}원</span></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if total_charge > 0:
            p_pct = copay_amt / total_charge * 100
            i_pct = 100 - p_pct
            st.markdown(f"""
            <div class='card' style='margin-top:1rem;'>
                <div class='card-title'>급여 분담 비율</div>
                <div style='display:flex; height:20px; border-radius:10px; overflow:hidden; margin-bottom:0.7rem; border:1px solid #eceff1;'>
                    <div style='width:{p_pct:.1f}%; background:#e65100;'></div>
                    <div style='width:{i_pct:.1f}%; background:#1565c0;'></div>
                </div>
                <div style='display:flex; gap:1.5rem; font-size:0.83rem; color:{st.get_option("theme.textColor") or "#1a1a2e"};'>
                    <div><span style='color:#e65100; font-weight:700;'>■</span> 환자 {p_pct:.1f}% ({copay_amt:,.0f}원)</div>
                    <div><span style='color:#1565c0; font-weight:700;'>■</span> 공단 {i_pct:.1f}% ({ins_amt:,.0f}원)</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div class='section-title'>📋 본인부담률 일람표 (2026년)</div>", unsafe_allow_html=True)
    rows_cp = [{"진료 구분": ft, "환자 구분": pt, "본인부담률": f"{r*100:.0f}%"}
               for ft, rates in COPAY_RATES.items() for pt, r in rates.items()]
    st.dataframe(pd.DataFrame(rows_cp), use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 5: 환산지수 & 용어
# ════════════════════════════════════════════
with tab5:
    st.markdown("<div class='section-title'>📊 연도별 환산지수 현황 (2024~2026)</div>", unsafe_allow_html=True)

    rows_i = []
    for yr in ["2024", "2025", "2026"]:
        for fac in CONVERSION_INDEX[yr]:
            for subj, idx in CONVERSION_INDEX[yr][fac].items():
                if idx is not None:
                    prev_idx = CONVERSION_INDEX[str(int(yr)-1)][fac].get(subj) if int(yr) > 2024 else None
                    diff = f"{idx - prev_idx:+.1f}원" if prev_idx else "-"
                    rows_i.append({
                        "연도": yr, "기관 종별": fac, "진료 과목": subj,
                        "환산지수": f"{idx:.1f}원", "전년 대비": diff,
                    })
    st.dataframe(pd.DataFrame(rows_i), use_container_width=True, hide_index=True)

    st.markdown("<div class='section-title'>📖 수가 계산 용어 해설</div>", unsafe_allow_html=True)

    terms = {
        "상대가치점수 (RVU, Relative Value Unit)":
            "각 의료행위의 자원 소모량을 상대적으로 나타낸 점수입니다. 의사업무량·진료비용·위험도의 합으로 구성되며, 건강보험정책심의위원회에서 결정합니다.",
        "환산지수 (Conversion Factor)":
            "상대가치점수 1점을 원화로 환산하는 단가입니다. 요양기관 종별·진료과목별로 다르며, 매년 건강보험공단과 협상을 통해 결정됩니다. (수가 = 점수 × 환산지수)",
        "본인부담금 (Co-payment)":
            "건강보험 진료 시 환자가 직접 부담하는 금액입니다. 기관 종별, 환자 특성(연령, 질환)에 따라 달라지며, 나머지는 건강보험공단이 부담합니다.",
        "가산 (Addition)":
            "야간·공휴일·응급·소아 등 특수한 상황에서 기본 수가에 일정 비율을 추가하는 제도입니다.",
        "급여항목 (Covered Service)":
            "건강보험이 적용되는 의료행위·약제·재료로, 기준에 따라 공단과 환자가 비용을 분담합니다.",
        "비급여항목 (Non-covered Service)":
            "건강보험 적용 대상이 아닌 항목으로, 환자가 전액 부담합니다. (예: 일부 미용·성형, 보양목적 진료 등)",
        "산정특례 (Special Exception)":
            "암·희귀질환·중증화상 등 중증질환자에 대해 본인부담률을 5~10%로 낮춰주는 제도입니다. 공단에 등록 후 적용됩니다.",
        "선별급여 (Selective Coverage)":
            "의학적 유효성은 있으나 비용 효과성 등이 불확실한 항목을 조건부로 급여 적용하는 제도입니다. 본인부담률이 높습니다(50~80%).",
        "의료급여 (Medical Aid)":
            "국민기초생활보장법에 따른 수급자에게 제공되는 의료보장 제도로, 건강보험과 별도의 본인부담 기준이 적용됩니다.",
        "요양급여비용 (Medical Benefit Fee)":
            "요양기관이 환자에게 의료서비스를 제공하고 건강보험공단에 청구하는 비용의 총칭입니다.",
    }

    for term, desc in terms.items():
        with st.expander(f"📌 {term}"):
            st.markdown(f"<div style='color:#37474f; font-size:0.9rem; line-height:1.8;'>{desc}</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>⚠️ 유의사항</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='notice-box'>
        <strong>본 계산기는 청구 전 참고용으로만 활용하시기 바랍니다.</strong><br>
        • 실제 청구 시에는 반드시 건강보험심사평가원 최신 고시 및 행위 급여목록을 확인하세요.<br>
        • 2026년 환산지수는 건강보험정책심의위원회 의결 기준이며, 세부 고시와 상이할 수 있습니다.<br>
        • 선별급여·예비급여·행위별 가산은 항목마다 세부 기준이 다릅니다.<br>
        • 의료급여 수급자는 별도의 본인부담 기준이 적용됩니다.<br>
        • 약제·치료재료 비용은 별도 계산이 필요합니다.
    </div>
    """, unsafe_allow_html=True)

# ─── 푸터 ───
st.markdown("""
<div style='text-align:center; padding:2rem 0 1rem; font-size:0.75rem; color:#90a4ae;
            border-top:1.5px solid #eceff1; margin-top:2.5rem;'>
    청구심사 도우미 · 수가 계산기 v2.1 · 2026년 환산지수 기준<br>
    병원 개원 및 경영 컨설팅 지원 도구 &nbsp;|&nbsp; ※ 실제 청구는 심사평가원 최신 고시를 따르세요.
</div>
""", unsafe_allow_html=True)
