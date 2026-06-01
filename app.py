import streamlit as st
import pandas as pd
import json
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
# CSS 스타일
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --primary: #1a5f7a;
    --primary-light: #2d8aad;
    --accent: #e8a838;
    --accent-light: #f5c96a;
    --bg-dark: #0d1b2a;
    --bg-card: #132438;
    --bg-card2: #1a2f45;
    --text-main: #e8f0f7;
    --text-muted: #7a9bb5;
    --success: #34c577;
    --warning: #f5a623;
    --danger: #e05252;
    --border: rgba(255,255,255,0.07);
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg-dark) !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    color: var(--text-main) !important;
}

[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text-main) !important;
}

.main-header {
    background: linear-gradient(135deg, var(--primary) 0%, #0a3550 60%, var(--bg-dark) 100%);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 2rem;
    border: 1px solid var(--primary-light);
    position: relative;
    overflow: hidden;
}
.main-header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(232,168,56,0.15) 0%, transparent 70%);
    border-radius: 50%;
}
.main-header h1 {
    font-size: 2rem;
    font-weight: 900;
    color: #fff;
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.5px;
}
.main-header p {
    font-size: 0.95rem;
    color: var(--text-muted);
    margin: 0;
}
.badge {
    display: inline-block;
    background: var(--accent);
    color: #1a1a1a;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 20px;
    margin-left: 10px;
    vertical-align: middle;
}

.card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1.2rem;
}
.card-title {
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--accent);
    margin-bottom: 1rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--border);
}

.result-box {
    background: linear-gradient(135deg, var(--primary) 0%, var(--bg-card2) 100%);
    border: 1.5px solid var(--primary-light);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-top: 1rem;
}
.result-main {
    font-size: 2.6rem;
    font-weight: 900;
    color: var(--accent);
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: -1px;
    line-height: 1.1;
}
.result-label {
    font-size: 0.82rem;
    color: var(--text-muted);
    margin-top: 0.3rem;
}
.result-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.55rem 0;
    border-bottom: 1px solid var(--border);
    font-size: 0.88rem;
}
.result-row:last-child { border-bottom: none; }
.result-row .label { color: var(--text-muted); }
.result-row .value {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    color: var(--text-main);
}
.result-row .value.accent { color: var(--accent); }

.info-chip {
    display: inline-block;
    background: rgba(45,138,173,0.18);
    border: 1px solid rgba(45,138,173,0.35);
    color: var(--primary-light);
    font-size: 0.78rem;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px;
}
.warn-chip {
    display: inline-block;
    background: rgba(245,166,35,0.15);
    border: 1px solid rgba(245,166,35,0.3);
    color: var(--warning);
    font-size: 0.78rem;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 3px;
}

.section-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #fff;
    margin: 1.5rem 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

.formula-box {
    background: var(--bg-dark);
    border: 1px solid var(--primary);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.9rem;
    color: var(--accent-light);
    margin: 0.8rem 0;
}

.stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1.8rem !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.3px !important;
    transition: all 0.2s !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(26,95,122,0.5) !important;
}

.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextInput > div > div > input {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-main) !important;
    border-radius: 8px !important;
}

.stSlider > div > div > div { background: var(--primary) !important; }

div[data-testid="metric-container"] {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
div[data-testid="metric-container"] label { color: var(--text-muted) !important; }
div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-family: 'JetBrains Mono', monospace !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: var(--bg-card) !important;
    border-radius: 10px !important;
    padding: 4px !important;
    gap: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--text-muted) !important;
    border-radius: 8px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-weight: 500 !important;
}
.stTabs [aria-selected="true"] {
    background: var(--primary) !important;
    color: white !important;
}

.stExpander {
    background: var(--bg-card2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}

.history-item {
    background: var(--bg-card2);
    border-left: 3px solid var(--primary-light);
    border-radius: 0 8px 8px 0;
    padding: 0.7rem 1rem;
    margin-bottom: 0.5rem;
    font-size: 0.84rem;
}
.history-item .time { color: var(--text-muted); font-size: 0.75rem; }
.history-item .amount { color: var(--accent); font-weight: 700; font-family: 'JetBrains Mono', monospace; }

footer { display: none !important; }
#MainMenu { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 데이터: 환산지수 (2024년 기준, 2025년 예정 포함)
# ─────────────────────────────────────────────
CONVERSION_INDEX = {
    "2024": {
        "의원급": {"의과": 93.7, "치과": 83.4, "한의과": 77.5},
        "병원급": {"의과": 79.3, "치과": 72.8, "한의과": 67.2},
        "종합병원": {"의과": 83.6, "치과": 75.1, "한의과": None},
        "상급종합병원": {"의과": 89.0, "치과": None, "한의과": None},
    },
    "2025": {
        "의원급": {"의과": 96.2, "치과": 85.6, "한의과": 79.4},
        "병원급": {"의과": 81.5, "치과": 74.6, "한의과": 68.9},
        "종합병원": {"의과": 85.8, "치과": 77.0, "한의과": None},
        "상급종합병원": {"의과": 91.2, "치과": None, "한의과": None},
    },
}

# 본인부담률
COPAY_RATES = {
    "외래 - 의원": {"일반": 0.30, "65세이상": 0.30, "6세미만": 0.21, "등록암환자": 0.05, "산정특례": 0.10},
    "외래 - 병원": {"일반": 0.40, "65세이상": 0.40, "6세미만": 0.28, "등록암환자": 0.05, "산정특례": 0.10},
    "외래 - 종합병원": {"일반": 0.45, "65세이상": 0.45, "6세미만": 0.32, "등록암환자": 0.05, "산정특례": 0.10},
    "외래 - 상급종합": {"일반": 0.60, "65세이상": 0.60, "6세미만": 0.42, "등록암환자": 0.05, "산정특례": 0.10},
    "입원": {"일반": 0.20, "65세이상": 0.20, "6세미만": 0.10, "등록암환자": 0.05, "산정특례": 0.10},
}

# 주요 행위 코드 예시 데이터베이스
ACT_CODE_DB = {
    "AA157": {"명칭": "초진 진찰료 (의과)", "점수": 14.07, "단위": "1회", "분류": "진찰료"},
    "AA158": {"명칭": "재진 진찰료 (의과)", "점수": 10.41, "단위": "1회", "분류": "진찰료"},
    "AA160": {"명칭": "초진 진찰료 (한의과)", "점수": 11.42, "단위": "1회", "분류": "진찰료"},
    "AA162": {"명칭": "재진 진찰료 (한의과)", "점수": 7.91, "단위": "1회", "분류": "진찰료"},
    "E6591": {"명칭": "복부 초음파 (기본)", "점수": 136.60, "단위": "1회", "분류": "영상"},
    "E6592": {"명칭": "흉부 초음파 (기본)", "점수": 126.25, "단위": "1회", "분류": "영상"},
    "E7001": {"명칭": "흉부X선 (PA)", "점수": 19.78, "단위": "1매", "분류": "방사선"},
    "E7011": {"명칭": "복부X선 (직립)", "점수": 15.44, "단위": "1매", "분류": "방사선"},
    "C3900": {"명칭": "일반혈액검사 (CBC)", "점수": 23.15, "단위": "1회", "분류": "검사"},
    "C3911": {"명칭": "혈액화학검사 (간기능)", "점수": 18.42, "단위": "1회", "분류": "검사"},
    "C4000": {"명칭": "소변검사 (일반)", "점수": 6.34, "단위": "1회", "분류": "검사"},
    "F0000": {"명칭": "단순처치 (소독/드레싱)", "점수": 8.62, "단위": "1회", "분류": "처치"},
    "N0010": {"명칭": "침 치료 (1부위)", "점수": 14.62, "단위": "1회", "분류": "한방"},
    "N0020": {"명칭": "침 치료 (2부위 이상)", "점수": 17.03, "단위": "1회", "분류": "한방"},
    "N0030": {"명칭": "뜸 치료 (간접구)", "점수": 10.25, "단위": "1회", "분류": "한방"},
    "N0031": {"명칭": "뜸 치료 (직접구)", "점수": 12.41, "단위": "1회", "분류": "한방"},
}

# 가산률 정보
ADDITION_RATES = {
    "야간가산 (18시~익일 09시)": {"rate": 0.30, "target": ["진찰료", "처치", "수술"]},
    "공휴일가산": {"rate": 0.30, "target": ["진찰료", "처치", "수술"]},
    "응급가산 (응급실)": {"rate": 0.50, "target": ["진찰료", "처치"]},
    "전문의 진찰 가산": {"rate": 0.15, "target": ["진찰료"]},
    "장기이식가산": {"rate": 0.50, "target": ["수술"]},
    "소아가산 (6세미만)": {"rate": 0.30, "target": ["진찰료", "처치", "수술", "검사"]},
}

# ─────────────────────────────────────────────
# 세션 상태 초기화
# ─────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []
if "cart" not in st.session_state:
    st.session_state.cart = []

# ─────────────────────────────────────────────
# 사이드바
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0 1.5rem 0;'>
        <div style='font-size:2.2rem;'>🏥</div>
        <div style='font-size:1.1rem; font-weight:900; color:#e8f0f7; margin-top:0.3rem;'>청구심사 도우미</div>
        <div style='font-size:0.75rem; color:#7a9bb5; margin-top:0.2rem;'>수가 계산기 v2.0</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<div style='font-size:0.78rem; font-weight:700; color:#e8a838; letter-spacing:1px; margin-bottom:0.6rem;'>📅 기준 연도</div>", unsafe_allow_html=True)
    year = st.selectbox("적용 연도", ["2025", "2024"], label_visibility="collapsed")

    st.markdown("<div style='font-size:0.78rem; font-weight:700; color:#e8a838; letter-spacing:1px; margin-bottom:0.6rem; margin-top:1rem;'>🏛 요양기관 종별</div>", unsafe_allow_html=True)
    facility = st.selectbox("기관 종별", ["의원급", "병원급", "종합병원", "상급종합병원"], label_visibility="collapsed")

    st.markdown("<div style='font-size:0.78rem; font-weight:700; color:#e8a838; letter-spacing:1px; margin-bottom:0.6rem; margin-top:1rem;'>🔬 진료 과목</div>", unsafe_allow_html=True)
    available_subjects = [k for k, v in CONVERSION_INDEX[year][facility].items() if v is not None]
    subject = st.selectbox("진료과목", available_subjects, label_visibility="collapsed")

    current_index = CONVERSION_INDEX[year][facility][subject]

    st.markdown("---")
    st.markdown(f"""
    <div class='card' style='margin-bottom:0;'>
        <div class='card-title'>현재 환산지수</div>
        <div style='font-family: JetBrains Mono, monospace; font-size: 2rem; font-weight: 900; color: #e8a838;'>
            {current_index:.1f}원
        </div>
        <div style='font-size: 0.78rem; color: #7a9bb5; margin-top:0.3rem;'>
            {year}년 {facility} {subject}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:1.5rem;'>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.78rem; font-weight:700; color:#e8a838; letter-spacing:1px; margin-bottom:0.6rem;'>📋 최근 계산 이력</div>", unsafe_allow_html=True)

    if st.session_state.history:
        for h in reversed(st.session_state.history[-5:]):
            st.markdown(f"""
            <div class='history-item'>
                <div class='time'>{h['time']}</div>
                <div>{h['label']}</div>
                <div class='amount'>{h['amount']:,.0f}원</div>
            </div>
            """, unsafe_allow_html=True)
        if st.button("이력 초기화"):
            st.session_state.history = []
            st.rerun()
    else:
        st.markdown("<div style='color:#7a9bb5; font-size:0.82rem;'>계산 이력이 없습니다.</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 메인 헤더
# ─────────────────────────────────────────────
st.markdown(f"""
<div class='main-header'>
    <h1>🏥 수가 계산기 <span class='badge'>{year}년 기준</span></h1>
    <p>환산지수 기반 수가 계산 도구 · 청구 전 빠른 확인용 · {facility} {subject} 적용</p>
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
    "📚 환산지수 정보"
])

# ════════════════════════════════════════════
# TAB 1: 수가 계산기
# ════════════════════════════════════════════
with tab1:
    col_left, col_right = st.columns([1.1, 0.9])

    with col_left:
        st.markdown("<div class='section-title'>⚙️ 계산 항목 설정</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>점수 입력</div>", unsafe_allow_html=True)

        input_method = st.radio(
            "입력 방식",
            ["직접 점수 입력", "행위코드로 선택"],
            horizontal=True,
            label_visibility="collapsed"
        )

        if input_method == "직접 점수 입력":
            col_s1, col_s2 = st.columns(2)
            with col_s1:
                score = st.number_input(
                    "상대가치점수",
                    min_value=0.0,
                    max_value=99999.0,
                    value=14.07,
                    step=0.01,
                    format="%.2f",
                    help="건강보험 행위 급여목록의 상대가치점수를 입력하세요."
                )
            with col_s2:
                quantity = st.number_input("수량/횟수", min_value=1, max_value=999, value=1)
            act_name = st.text_input("행위명 (선택)", placeholder="예: 초진 진찰료")
        else:
            code_options = {f"[{k}] {v['명칭']} ({v['점수']}점)": (v['점수'], v['명칭'])
                           for k, v in ACT_CODE_DB.items()}
            selected_code = st.selectbox("행위코드 선택", list(code_options.keys()))
            score, act_name = code_options[selected_code]
            quantity = st.number_input("수량/횟수", min_value=1, max_value=999, value=1)
            st.markdown(f"<div class='info-chip'>점수: {score:.2f}</div><div class='info-chip'>단위: 1회</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>가산 적용</div>", unsafe_allow_html=True)

        add_options = list(ADDITION_RATES.keys())
        selected_additions = st.multiselect(
            "가산 항목 선택 (복수 선택 가능)",
            add_options,
            label_visibility="collapsed"
        )

        total_addition_rate = sum(ADDITION_RATES[a]["rate"] for a in selected_additions)
        if selected_additions:
            for a in selected_additions:
                r = ADDITION_RATES[a]["rate"]
                st.markdown(f"<span class='warn-chip'>+{r*100:.0f}% {a}</span>", unsafe_allow_html=True)
            st.markdown(f"<div style='margin-top:0.5rem; font-size:0.85rem; color:#e8a838;'>총 가산율: +{total_addition_rate*100:.0f}%</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>환산지수 설정</div>", unsafe_allow_html=True)

        use_custom_index = st.toggle("환산지수 직접 입력", value=False)
        if use_custom_index:
            custom_index = st.number_input(
                "환산지수 (원)",
                min_value=1.0,
                max_value=200.0,
                value=float(current_index),
                step=0.1,
                format="%.1f"
            )
            applied_index = custom_index
        else:
            applied_index = current_index
            st.markdown(f"<div class='info-chip'>적용 환산지수: {applied_index:.1f}원 ({year}년 {facility} {subject})</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        calc_button = st.button("🔢 수가 계산하기", type="primary")

    with col_right:
        st.markdown("<div class='section-title'>📊 계산 결과</div>", unsafe_allow_html=True)

        st.markdown("""
        <div class='formula-box'>
        수가(원) = 상대가치점수 × 환산지수 × 수량<br>
        + 가산액 (수가 × 가산율)
        </div>
        """, unsafe_allow_html=True)

        if calc_button:
            base_score = score * quantity
            base_fee = base_score * applied_index
            addition_fee = base_fee * total_addition_rate
            total_fee = base_fee + addition_fee

            # 이력 저장
            st.session_state.history.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "label": act_name if act_name else f"점수 {score:.2f}",
                "amount": total_fee,
            })

            st.markdown(f"""
            <div class='result-box'>
                <div style='font-size:0.8rem; color:#7a9bb5; margin-bottom:0.3rem;'>총 청구 수가</div>
                <div class='result-main'>₩ {total_fee:,.0f}</div>
                <div class='result-label'>{act_name if act_name else '계산 결과'} · {quantity}회</div>

                <div style='margin-top:1.5rem;'>
                    <div class='result-row'>
                        <span class='label'>상대가치점수</span>
                        <span class='value'>{score:.2f} × {quantity} = {base_score:.2f}점</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>환산지수</span>
                        <span class='value'>{applied_index:.1f}원/점</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>기본 수가</span>
                        <span class='value'>{base_fee:,.0f}원</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>가산액 (+{total_addition_rate*100:.0f}%)</span>
                        <span class='value'>{addition_fee:,.0f}원</span>
                    </div>
                    <div class='result-row'>
                        <span class='label' style='font-weight:700; color:#e8f0f7;'>총 청구액</span>
                        <span class='value accent'>{total_fee:,.0f}원</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # 연도별 비교
            if year == "2025":
                other_year = "2024"
            else:
                other_year = "2025"

            other_idx_data = CONVERSION_INDEX[other_year][facility].get(subject)
            if other_idx_data:
                other_fee = score * quantity * other_idx_data * (1 + total_addition_rate)
                diff = total_fee - other_fee
                diff_pct = (diff / other_fee) * 100 if other_fee else 0

                st.markdown(f"""
                <div class='card' style='margin-top:1rem;'>
                    <div class='card-title'>연도별 비교</div>
                    <div class='result-row'>
                        <span class='label'>{other_year}년 동일 조건</span>
                        <span class='value'>{other_fee:,.0f}원</span>
                    </div>
                    <div class='result-row'>
                        <span class='label'>{year}년 vs {other_year}년 차액</span>
                        <span class='value' style='color:{"#34c577" if diff >= 0 else "#e05252"};'>
                            {"+" if diff >= 0 else ""}{diff:,.0f}원 ({diff_pct:+.1f}%)
                        </span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            # 미리보기
            preview_fee = score * quantity * applied_index * (1 + total_addition_rate)
            st.markdown(f"""
            <div class='card' style='border: 1px dashed rgba(45,138,173,0.4); text-align:center; padding: 2.5rem 1rem;'>
                <div style='font-size:1.8rem; color:#2d8aad; margin-bottom:0.5rem;'>🔢</div>
                <div style='color:#7a9bb5; font-size:0.9rem;'>계산하기 버튼을 누르면<br>결과가 표시됩니다</div>
                <div style='margin-top:1rem; font-size:0.82rem; color:#4a7a9b;'>예상액: 약 {preview_fee:,.0f}원</div>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 2: 행위코드 검색
# ════════════════════════════════════════════
with tab2:
    st.markdown("<div class='section-title'>🔍 행위코드 검색 및 수가 조회</div>", unsafe_allow_html=True)

    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        search_query = st.text_input(
            "검색",
            placeholder="코드 또는 행위명 검색 (예: 초진, 초음파, CBC...)",
            label_visibility="collapsed"
        )
    with col_s2:
        filter_cat = st.selectbox(
            "분류",
            ["전체"] + list(set(v["분류"] for v in ACT_CODE_DB.values())),
            label_visibility="collapsed"
        )

    filtered = {}
    for code, info in ACT_CODE_DB.items():
        cat_match = (filter_cat == "전체" or info["분류"] == filter_cat)
        query_match = (not search_query or
                      search_query.lower() in code.lower() or
                      search_query in info["명칭"])
        if cat_match and query_match:
            filtered[code] = info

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
                f"수가({year}년, 원)": f"{fee:,.0f}",
            })

        df = pd.DataFrame(rows)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "코드": st.column_config.TextColumn("코드", width="small"),
                "분류": st.column_config.TextColumn("분류", width="small"),
                "행위명": st.column_config.TextColumn("행위명", width="large"),
                "점수": st.column_config.TextColumn("점수", width="small"),
                f"수가({year}년, 원)": st.column_config.TextColumn(f"수가({year}년)", width="medium"),
            }
        )

        st.markdown(f"<div style='font-size:0.82rem; color:#7a9bb5; margin-top:0.5rem;'>총 {len(filtered)}개 항목 · 환산지수 {applied_index:.1f}원 적용</div>", unsafe_allow_html=True)

        # 상세 계산 패널
        st.markdown("<div class='section-title'>📐 선택 코드 상세 계산</div>", unsafe_allow_html=True)
        sel_code = st.selectbox("행위코드 선택", list(filtered.keys()),
                                format_func=lambda x: f"[{x}] {ACT_CODE_DB[x]['명칭']}")
        sel_qty = st.number_input("수량", min_value=1, max_value=999, value=1, key="tab2_qty")

        info = ACT_CODE_DB[sel_code]
        fee_2024 = info["점수"] * CONVERSION_INDEX["2024"][facility].get(subject, 0) if CONVERSION_INDEX["2024"][facility].get(subject) else None
        fee_2025 = info["점수"] * CONVERSION_INDEX["2025"][facility].get(subject, 0) if CONVERSION_INDEX["2025"][facility].get(subject) else None
        fee_current = info["점수"] * sel_qty * applied_index

        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            st.metric("상대가치점수", f"{info['점수']:.2f}점")
        with col_m2:
            st.metric(f"{year}년 수가 (×{sel_qty})", f"{fee_current:,.0f}원")
        with col_m3:
            if fee_2024 and fee_2025:
                diff = fee_2025 - fee_2024
                st.metric("2025년 vs 2024년", f"{diff:+,.0f}원", f"{(diff/fee_2024)*100:+.1f}%")
    else:
        st.markdown("<div style='text-align:center; color:#7a9bb5; padding:2rem;'>검색 결과가 없습니다.</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 3: 복합 청구 계산 (장바구니)
# ════════════════════════════════════════════
with tab3:
    st.markdown("<div class='section-title'>🛒 복합 청구 계산기</div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.85rem; color:#7a9bb5; margin-bottom:1rem;'>여러 행위를 한번에 추가하여 총 청구액을 계산합니다.</div>", unsafe_allow_html=True)

    col_a, col_b = st.columns([1.2, 0.8])
    with col_a:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>항목 추가</div>", unsafe_allow_html=True)

        add_method = st.radio("추가 방식", ["코드 선택", "직접 입력"], horizontal=True, key="cart_method")

        if add_method == "코드 선택":
            cart_code = st.selectbox(
                "행위코드",
                list(ACT_CODE_DB.keys()),
                format_func=lambda x: f"[{x}] {ACT_CODE_DB[x]['명칭']}",
                key="cart_code"
            )
            cart_score = ACT_CODE_DB[cart_code]["점수"]
            cart_name = ACT_CODE_DB[cart_code]["명칭"]
            st.markdown(f"<div class='info-chip'>점수: {cart_score:.2f}</div>", unsafe_allow_html=True)
        else:
            cart_name = st.text_input("행위명", placeholder="직접 입력", key="cart_name_input")
            cart_score = st.number_input("점수", min_value=0.01, value=10.0, step=0.01, key="cart_score_input")

        cart_qty = st.number_input("수량", min_value=1, max_value=999, value=1, key="cart_qty")
        cart_add = st.multiselect("가산 항목", list(ADDITION_RATES.keys()), key="cart_add")
        cart_add_rate = sum(ADDITION_RATES[a]["rate"] for a in cart_add)

        if st.button("➕ 항목 추가", key="add_cart"):
            if cart_name or add_method == "코드 선택":
                item_fee = cart_score * cart_qty * applied_index * (1 + cart_add_rate)
                st.session_state.cart.append({
                    "행위명": cart_name,
                    "점수": cart_score,
                    "수량": cart_qty,
                    "가산율": cart_add_rate,
                    "수가": item_fee,
                })
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>청구 항목 목록</div>", unsafe_allow_html=True)

        if st.session_state.cart:
            total_cart = 0
            for i, item in enumerate(st.session_state.cart):
                total_cart += item["수가"]
                col_i1, col_i2 = st.columns([3, 1])
                with col_i1:
                    st.markdown(f"""
                    <div style='font-size:0.84rem; line-height:1.5;'>
                        <span style='color:#e8f0f7; font-weight:600;'>{item['행위명']}</span><br>
                        <span style='color:#7a9bb5;'>{item['점수']:.2f}점 × {item['수량']}
                        {"× +" + str(int(item['가산율']*100)) + "%" if item['가산율'] else ""}</span>
                    </div>
                    """, unsafe_allow_html=True)
                with col_i2:
                    st.markdown(f"<div style='text-align:right; font-family: JetBrains Mono; color:#e8a838; font-size:0.85rem;'>{item['수가']:,.0f}원</div>", unsafe_allow_html=True)

                if st.button("✕", key=f"del_{i}", help="항목 삭제"):
                    st.session_state.cart.pop(i)
                    st.rerun()
                st.markdown("<hr style='border-color: rgba(255,255,255,0.07); margin:0.3rem 0;'>", unsafe_allow_html=True)

            st.markdown(f"""
            <div style='margin-top:1rem; padding-top:0.8rem; border-top:2px solid #e8a838;'>
                <div style='display:flex; justify-content:space-between; align-items:center;'>
                    <span style='font-weight:700; color:#e8f0f7;'>총 청구액</span>
                    <span style='font-family: JetBrains Mono; font-size:1.3rem; font-weight:900; color:#e8a838;'>
                        {total_cart:,.0f}원
                    </span>
                </div>
                <div style='font-size:0.78rem; color:#7a9bb5; text-align:right; margin-top:0.2rem;'>
                    {len(st.session_state.cart)}개 항목
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🗑 전체 초기화", key="clear_cart"):
                st.session_state.cart = []
                st.rerun()

            # 청구서 다운로드
            cart_df = pd.DataFrame(st.session_state.cart)
            cart_df["수가"] = cart_df["수가"].round(0).astype(int)
            csv = cart_df.to_csv(index=False, encoding="utf-8-sig")
            st.download_button(
                "📥 청구 내역 CSV 다운로드",
                data=csv,
                file_name=f"청구내역_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                mime="text/csv"
            )
        else:
            st.markdown("<div style='text-align:center; color:#7a9bb5; padding:2rem; font-size:0.85rem;'>항목을 추가해주세요.</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 4: 본인부담금 계산
# ════════════════════════════════════════════
with tab4:
    st.markdown("<div class='section-title'>💰 본인부담금 계산기</div>", unsafe_allow_html=True)

    col_p1, col_p2 = st.columns([1, 1])

    with col_p1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>환자 정보</div>", unsafe_allow_html=True)

        copay_facility_type = st.selectbox(
            "진료 구분",
            list(COPAY_RATES.keys()),
            key="copay_facility"
        )

        patient_type = st.selectbox(
            "환자 구분",
            list(COPAY_RATES[copay_facility_type].keys()),
            key="copay_patient"
        )

        total_charge = st.number_input(
            "총 진료비 (원)",
            min_value=0,
            max_value=100_000_000,
            value=50000,
            step=100,
            help="계산된 총 수가를 입력하세요."
        )

        non_covered = st.number_input(
            "비급여 금액 (원)",
            min_value=0,
            max_value=100_000_000,
            value=0,
            step=100,
            help="비급여 항목 금액을 별도 입력하세요."
        )

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("<div class='card-title'>추가 감면</div>", unsafe_allow_html=True)

        discount = st.number_input("추가 감면액 (원)", min_value=0, value=0, step=100,
                                   help="장애인, 의료급여 등 추가 감면액")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_p2:
        copay_rate = COPAY_RATES[copay_facility_type][patient_type]
        covered_amount = total_charge
        copay_amount = round(covered_amount * copay_rate)
        insurance_amount = covered_amount - copay_amount
        final_patient_pay = max(0, copay_amount - discount) + non_covered

        st.markdown(f"""
        <div class='result-box' style='margin-top:0;'>
            <div style='font-size:0.8rem; color:#7a9bb5; margin-bottom:0.3rem;'>환자 최종 부담액</div>
            <div class='result-main'>₩ {final_patient_pay:,.0f}</div>
            <div class='result-label'>{copay_facility_type} · {patient_type} · 본인부담률 {copay_rate*100:.0f}%</div>

            <div style='margin-top:1.5rem;'>
                <div class='result-row'>
                    <span class='label'>급여 진료비</span>
                    <span class='value'>{covered_amount:,.0f}원</span>
                </div>
                <div class='result-row'>
                    <span class='label'>본인부담율</span>
                    <span class='value'>{copay_rate*100:.0f}%</span>
                </div>
                <div class='result-row'>
                    <span class='label'>본인부담금 (급여)</span>
                    <span class='value'>{copay_amount:,.0f}원</span>
                </div>
                <div class='result-row'>
                    <span class='label'>공단부담금</span>
                    <span class='value'>{insurance_amount:,.0f}원</span>
                </div>
                <div class='result-row'>
                    <span class='label'>비급여 부담액</span>
                    <span class='value'>{non_covered:,.0f}원</span>
                </div>
                <div class='result-row'>
                    <span class='label'>추가 감면</span>
                    <span class='value'>-{discount:,.0f}원</span>
                </div>
                <div class='result-row'>
                    <span class='label' style='font-weight:700; color:#e8f0f7;'>환자 최종 납부액</span>
                    <span class='value accent'>{final_patient_pay:,.0f}원</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 비율 시각화
        if total_charge > 0:
            copay_pct = copay_amount / total_charge * 100
            ins_pct = insurance_amount / total_charge * 100
            st.markdown(f"""
            <div class='card' style='margin-top:1rem;'>
                <div class='card-title'>급여 분담 비율</div>
                <div style='display:flex; height:18px; border-radius:9px; overflow:hidden; margin-bottom:0.8rem;'>
                    <div style='width:{copay_pct:.1f}%; background:#e8a838;'></div>
                    <div style='width:{ins_pct:.1f}%; background:#1a5f7a;'></div>
                </div>
                <div style='display:flex; gap:1.5rem; font-size:0.82rem;'>
                    <div><span style='color:#e8a838;'>■</span> 환자 {copay_pct:.1f}%</div>
                    <div><span style='color:#1a5f7a;'>■</span> 공단 {ins_pct:.1f}%</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # 본인부담률 전체 표
    st.markdown("<div class='section-title'>📋 본인부담률 일람표</div>", unsafe_allow_html=True)
    copay_table_data = []
    for facility_type, rates in COPAY_RATES.items():
        for patient, rate in rates.items():
            copay_table_data.append({
                "진료 구분": facility_type,
                "환자 구분": patient,
                "본인부담률": f"{rate*100:.0f}%"
            })

    copay_df = pd.DataFrame(copay_table_data)
    st.dataframe(copay_df, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 5: 환산지수 정보
# ════════════════════════════════════════════
with tab5:
    st.markdown("<div class='section-title'>📚 연도별 환산지수 현황</div>", unsafe_allow_html=True)

    # 환산지수 전체 표
    rows_idx = []
    for yr in ["2024", "2025"]:
        for fac in CONVERSION_INDEX[yr]:
            for subj, idx in CONVERSION_INDEX[yr][fac].items():
                if idx is not None:
                    diff = None
                    if yr == "2025":
                        prev = CONVERSION_INDEX["2024"][fac].get(subj)
                        if prev:
                            diff = idx - prev
                    rows_idx.append({
                        "연도": yr,
                        "기관 종별": fac,
                        "진료 과목": subj,
                        "환산지수": f"{idx:.1f}원",
                        "전년 대비": f"{diff:+.1f}원" if diff is not None else "-",
                    })

    idx_df = pd.DataFrame(rows_idx)
    st.dataframe(idx_df, use_container_width=True, hide_index=True)

    st.markdown("<div class='section-title'>📖 수가 계산 용어 해설</div>", unsafe_allow_html=True)

    terms = {
        "상대가치점수 (RVU)": "각 의료행위의 상대적 가치를 점수로 나타낸 것. 의사업무량, 진료비용, 위험도의 합으로 구성됩니다.",
        "환산지수": "상대가치점수 1점을 원화로 환산하는 비율. 요양기관 종별, 진료과목별로 다르며 매년 건강보험공단과 협상을 통해 결정됩니다.",
        "본인부담금": "건강보험 진료 시 환자가 직접 부담하는 금액. 요양기관 종별, 환자 특성에 따라 달라집니다.",
        "가산": "야간·공휴일·응급·소아 등 특수한 상황에서 기본 수가에 일정 비율을 더하는 것.",
        "급여항목": "건강보험이 적용되는 의료행위. 비급여와 구분됩니다.",
        "비급여항목": "건강보험이 적용되지 않아 환자가 전액 부담하는 항목.",
        "산정특례": "암, 희귀질환 등 중증질환자에 대해 본인부담률을 낮춰주는 제도 (5~10%).",
        "요양급여비용": "건강보험 환자에게 제공한 의료서비스에 대해 공단에 청구하는 비용.",
    }

    for term, desc in terms.items():
        with st.expander(f"📌 {term}"):
            st.markdown(f"<div style='color:#e8f0f7; font-size:0.9rem; line-height:1.7;'>{desc}</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='card' style='margin-top:1.5rem; border-color: rgba(245,166,35,0.3);'>
        <div class='card-title' style='color:#f5a623;'>⚠️ 유의사항</div>
        <div style='font-size:0.84rem; color:#7a9bb5; line-height:1.8;'>
        • 본 계산기는 <strong style='color:#e8f0f7;'>청구 전 참고용</strong>으로만 활용하시기 바랍니다.<br>
        • 실제 청구 시에는 반드시 최신 건강보험 행위 급여목록 및 공단 고시를 확인하세요.<br>
        • 환산지수는 매년 변경되며, 본 도구의 데이터는 주기적으로 업데이트가 필요합니다.<br>
        • 선별급여, 예비급여 항목의 경우 본인부담률이 다를 수 있습니다.<br>
        • 의료급여 수급자는 별도 기준이 적용됩니다.
        </div>
    </div>
    """, unsafe_allow_html=True)

# 푸터
st.markdown("""
<div style='text-align:center; padding:2rem 0 1rem; font-size:0.75rem; color:#4a6a85; border-top:1px solid rgba(255,255,255,0.05); margin-top:2rem;'>
    청구심사 도우미 · 수가 계산기 v2.0 · 병원 개원 및 경영 컨설팅 지원 도구<br>
    ※ 본 계산기는 참고용입니다. 실제 청구는 건강보험심사평가원 기준을 따르세요.
</div>
""", unsafe_allow_html=True)
