import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="單字與筆記智慧查詢站",
    page_icon="📘",
    layout="wide",
)

# --- 1. CSS: Nền trắng sáng, xanh ngọc - xanh dương, giao diện 2 cột hiện đại ---
st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FA;
        color: #0F172A;
    }

    /* Thanh tiêu đề gọn kiểu Top Bar */
    .top-bar {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px 24px;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .top-title {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0369A1;
        margin: 0;
    }
    .top-sub {
        font-size: 0.92rem;
        color: #475569;
        margin: 4px 0 0 0;
    }

    /* Thẻ KPI dạng pill card */
    .mini-kpi {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-bottom: 3px solid #0EA5E9;
        border-radius: 12px;
        padding: 12px 16px;
    }
    .mini-kpi-label {
        font-size: 0.8rem;
        color: #64748B;
        font-weight: 600;
    }
    .mini-kpi-val {
        font-size: 1.45rem;
        font-weight: 800;
        color: #0F172A;
        margin-top: 2px;
    }

    /* Khung bảng điều khiển bên trái */
    .panel-box {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
</style>
""", unsafe_allow_html=True)


# --- 2. Dữ liệu mẫu (thay bằng dữ liệu CSV / SQLite / JSON của bạn) ---
@st.cache_data
def load_data():
    return pd.DataFrame([
        {"項目": "resilient", "類別": "英文單字", "科目": "英文", "重要度": 90, "重點說明": "有韌性的、能快速復原的"},
        {"項目": "ambiguous", "類別": "英文單字", "科目": "英文", "重要度": 86, "重點說明": "模稜兩可的、曖昧不明的"},
        {"項目": "二分搜尋法", "類別": "學習筆記", "科目": "演算法", "重要度": 95, "重點說明": "已排序陣列每次折半，時間複雜度 O(log n)"},
        {"項目": "倒排索引", "類別": "學習筆記", "科目": "索引與檢索", "重要度": 92, "重點說明": "建立詞彙到文件的映射表，加速關鍵字查詢"},
        {"項目": "SQL 聚合與篩選", "類別": "學習筆記", "科目": "資料庫", "重要度": 88, "重點說明": "利用 WHERE 過濾與 GROUP BY 進行統計"},
        {"項目": "AI 代理決策流程", "類別": "學習筆記", "科目": "AI Agent", "重要度": 91, "重點說明": "感知環境、推理規劃、執行動作與回饋調整"},
    ])


df = load_data()

# --- 3. Top Header ---
st.markdown("""
<div class="top-bar">
    <div>
        <div class="top-title">📘 單字與筆記智慧查詢站</div>
        <div class="top-sub">雙欄式互動工作台・整合智慧推薦、索引檢索、條件篩選與效能分析</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- 4. Hàng 4 thẻ thống kê ---
k1, k2, k3, k4 = st.columns(4)
k1.markdown(f'<div class="mini-kpi"><div class="mini-kpi-label">收錄筆數</div><div class="mini-kpi-val">{len(df)} 筆</div></div>', unsafe_allow_html=True)
k2.markdown(f'<div class="mini-kpi"><div class="mini-kpi-label">涵蓋科目</div><div class="mini-kpi-val">{df["科目"].nunique()} 類</div></div>', unsafe_allow_html=True)
k3.markdown(f'<div class="mini-kpi"><div class="mini-kpi-label">平均重要度</div><div class="mini-kpi-val">{int(df["重要度"].mean())} 分</div></div>', unsafe_allow_html=True)
k4.markdown('<div class="mini-kpi"><div class="mini-kpi-label">介面模式</div><div class="mini-kpi-val">雙欄互動</div></div>', unsafe_allow_html=True)

st.write("")

# --- 5. Bố cục 2 cột: Trái (chọn chức năng + bộ lọc) | Phải (hiển thị kết quả) ---
left_col, right_col = st.columns([1.05, 1.95], gap="large")

with left_col:
    st.markdown('<div class="panel-box">', unsafe_allow_html=True)
    mode = st.radio(
        "功能模式切換",
        [
            "🎯 智慧複習推薦",
            "🔎 關鍵字索引查詢",
            "🧮 條件篩選與統計",
            "⏱️ 搜尋效能實驗",
        ],
    )
    st.divider()
    min_imp = st.slider("最低重要度門檻", 50, 100, 80, step=1)
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    base_df = df[df["重要度"] >= min_imp]

    if mode == "🎯 智慧複習推薦":
        st.subheader("🎯 智慧複習推薦")
        focus = st.selectbox("選擇想加強的科目／方向", ["全部方向"] + sorted(df["科目"].unique().tolist()))
        out_df = base_df if focus == "全部方向" else base_df[base_df["科目"] == focus]
        st.dataframe(out_df, use_container_width=True, hide_index=True)

    elif mode == "🔎 關鍵字索引查詢":
        st.subheader("🔎 關鍵字索引查詢")
        kw = st.text_input("輸入單字、科目或筆記關鍵字", placeholder="例如：索引、演算法、resilient...")
        if kw.strip():
            q = kw.strip().lower()
            out_df = base_df[base_df.apply(lambda r: q in " ".join(r.astype(str)).lower(), axis=1)]
        else:
            out_df = base_df
        st.dataframe(out_df, use_container_width=True, hide_index=True)

    elif mode == "🧮 條件篩選與統計":
        st.subheader("🧮 條件篩選與統計")
        cat = st.multiselect("選擇資料類別", sorted(df["類別"].unique().tolist()), default=sorted(df["類別"].unique().tolist()))
        out_df = base_df[base_df["類別"].isin(cat)] if cat else base_df.iloc[0:0]
        st.dataframe(out_df, use_container_width=True, hide_index=True)
        if not out_df.empty:
            st.bar_chart(out_df.set_index("項目")["重要度"], color="#0EA5E9")

    elif mode == "⏱️ 搜尋效能實驗":
        st.subheader("⏱️ 搜尋效能實驗")
        n = st.select_slider("資料筆數規模 (N)", options=[100, 1000, 10000, 100000, 1000000], value=100000)
        c_a, c_b = st.columns(2)
        c_a.metric("循序搜尋平均比較次數", f"{n // 2:,} 次")
        c_b.metric("二分搜尋最多比較次數", f"{n.bit_length()} 次")