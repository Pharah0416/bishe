import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
from kiwipiepy import Kiwi
import matplotlib.pyplot as plt
import platform
from collections import Counter

st.set_page_config(page_title="강의 평가 분석 시스템", layout="wide")

st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #f0f2f6;
}
.card {
    background-color: #ffffff;
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.step-card {
    background-color: #ffffff;
    border-left: 4px solid #4A6FA5;
    border-radius: 8px;
    padding: 16px 20px;
    margin-bottom: 14px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.section-divider {
    border: none;
    border-top: 1px solid #e8e8e8;
    margin: 28px 0;
}
.objective-num {
    font-size: 22px;
    font-weight: 700;
    color: #4A6FA5;
    margin-bottom: 4px;
}
.objective-title {
    font-size: 16px;
    font-weight: 600;
    color: #2c2c2c;
    margin-bottom: 6px;
}
.objective-desc {
    font-size: 14px;
    color: #555;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("data.csv", encoding="utf-8-sig")

@st.cache_resource
def get_kiwi():
    return Kiwi()

@st.cache_data
def extract_nouns(text):
    kiwi = get_kiwi()
    result = kiwi.analyze(text)
    nouns = []
    for token in result[0][0]:
        if token.tag in ("NNG", "NNP") and len(token.form) > 1:
            nouns.append(token.form)
    return nouns

@st.cache_data
def generate_wordcloud(text, font_path):
    wc = WordCloud(
        font_path=font_path,
        background_color="white",
        width=900,
        height=450,
        max_words=80,
        colormap="Blues"
    ).generate(text)
    return wc

def get_font_path():
    system = platform.system()
    if system == "Windows":
        return "C:/Windows/Fonts/malgun.ttf"
    elif system == "Darwin":
        return "/System/Library/Fonts/AppleSDGothicNeo.ttc"
    else:
        return "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"

POSITIVE_WORDS = [
    "유익", "좋고", "좋았", "만족", "친절", "명확", "체계", "열정", "성실",
    "훌륭", "최고", "도움", "재미", "흥미", "실용", "알기", "쉬웠", "잘",
    "정리", "복습", "실무", "연결", "답변", "피드백", "칭찬", "완벽", "추천"
]

NEGATIVE_WORDS = [
    "어려웠", "불편", "아쉬웠", "부족", "늦었", "불명확", "개선", "빨라",
    "따라가기", "낮아", "없었", "힘들", "어렵", "불만", "실망", "지루",
    "업데이트되지", "집중도가", "과제가", "많았", "어수선", "불친절"
]

def analyze_sentiment(review):
    pos = sum(1 for w in POSITIVE_WORDS if w in review)
    neg = sum(1 for w in NEGATIVE_WORDS if w in review)
    if pos > neg:
        return "긍정"
    elif neg > pos:
        return "부정"
    else:
        return "중립"

df = load_data()
df["감성"] = df["review"].apply(analyze_sentiment)

page = st.sidebar.radio(
    "메뉴",
    ["홈", "데이터 분석", "키워드 분석", "프로젝트 소개"]
)

if page == "홈":
    st.title("강의평가 데이터 기반 강의 품질 분석 및 시각화 시스템 개발")
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("시스템 소개")
    st.markdown("""
    <div class='card'>
    본 시스템은 강의평가 정량 데이터와 학생 후기 정성 데이터를 결합하여 강의 품질을 다각도로 분석하고 시각화하는 플랫폼입니다.<br><br>
    에브리타임 등 온라인 커뮤니티에서 수집된 학생 후기와 공식 강의평가 점수를 통합하여, 학생과 교수 모두에게 실질적인 인사이트를 제공합니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("데이터 현황")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("총 데이터 수", f"{len(df)}건")
    c2.metric("과목 수", f"{df['course'].nunique()}개")
    c3.metric("교수 수", f"{df['professor'].nunique()}명")
    c4.metric("평균 평점", f"{df['rating'].mean():.2f}점")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("프로젝트 목적")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>01</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>강의 품질 분석</div>
            <div class='objective-desc'>강의평가 정량 데이터와 학생 후기 정성 데이터를 결합하여 강의 품질을 체계적으로 분석합니다.</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>02</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>개선점 도출</div>
            <div class='objective-desc'>교수 및 교과목별 강점과 개선 필요 영역을 명확히 식별하여 구체적인 개선 방향을 제시합니다.</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>03</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>수강신청 참고</div>
            <div class='objective-desc'>학생들이 수강신청 시 실질적으로 참고할 수 있는 객관적 지표를 제공합니다.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("주요 기능")
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        st.markdown("""
        <div class='card' style='text-align:center'>
            <div style='font-weight:600; font-size:15px; margin-top:4px'>시계열 분석</div>
            <div style='font-size:13px; color:#666; margin-top:4px'>학기별 평점 변화 추이</div>
        </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
        <div class='card' style='text-align:center'>
            <div style='font-weight:600; font-size:15px; margin-top:4px'>비교 분석</div>
            <div style='font-size:13px; color:#666; margin-top:4px'>과목·교수별 평점 비교</div>
        </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
        <div class='card' style='text-align:center'>
            <div style='font-weight:600; font-size:15px; margin-top:4px'>키워드 분석</div>
            <div style='font-size:13px; color:#666; margin-top:4px'>워드클라우드 시각화</div>
        </div>
        """, unsafe_allow_html=True)
    with f4:
        st.markdown("""
        <div class='card' style='text-align:center'>
            <div style='font-weight:600; font-size:15px; margin-top:4px'>감성 분석</div>
            <div style='font-size:13px; color:#666; margin-top:4px'>긍정·부정·중립 비율</div>
        </div>
        """, unsafe_allow_html=True)

elif page == "데이터 분석":
    st.title("데이터 분석")
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("필터 선택")
    col1, col2, col3 = st.columns(3)
    with col1:
        selected_course = st.selectbox("과목 선택", ["전체"] + sorted(df["course"].unique().tolist()))
    with col2:
        selected_professor = st.selectbox("교수 선택", ["전체"] + sorted(df["professor"].unique().tolist()))
    with col3:
        selected_semester = st.selectbox("학기 선택", ["전체"] + sorted(df["semester"].unique().tolist()))

    filtered = df.copy()
    if selected_course != "전체":
        filtered = filtered[filtered["course"] == selected_course]
    if selected_professor != "전체":
        filtered = filtered[filtered["professor"] == selected_professor]
    if selected_semester != "전체":
        filtered = filtered[filtered["semester"] == selected_semester]

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("학기별 평점 변화")
    semester_order = sorted(df["semester"].unique().tolist())
    line_data = filtered.groupby("semester")["rating"].mean().reset_index()
    line_data["semester"] = pd.Categorical(line_data["semester"], categories=semester_order, ordered=True)
    line_data = line_data.sort_values("semester")
    fig_line = px.line(
        line_data,
        x="semester",
        y="rating",
        markers=True,
        labels={"semester": "학기", "rating": "평균 평점"},
        range_y=[0, 5]
    )
    fig_line.update_traces(line_color="#4A6FA5", marker=dict(size=9, color="#4A6FA5"))
    fig_line.update_layout(plot_bgcolor="white", paper_bgcolor="white",
                           xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#f0f0f0"))
    st.plotly_chart(fig_line, use_container_width=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["과목별 평균 평점 비교", "교수별 평균 평점 비교"])

    with tab1:
        course_data = filtered.groupby("course")["rating"].mean().reset_index().sort_values("rating", ascending=False)
        fig_bar1 = px.bar(
            course_data,
            x="course",
            y="rating",
            labels={"course": "과목", "rating": "평균 평점"},
            color="rating",
            color_continuous_scale=["#AEC6E8", "#4A6FA5"],
            range_y=[0, 5],
            text=course_data["rating"].round(2)
        )
        fig_bar1.update_traces(textposition="outside")
        fig_bar1.update_layout(coloraxis_showscale=False, plot_bgcolor="white",
                               paper_bgcolor="white", yaxis=dict(gridcolor="#f0f0f0"))
        st.plotly_chart(fig_bar1, use_container_width=True)

    with tab2:
        prof_data = filtered.groupby("professor")["rating"].mean().reset_index().sort_values("rating", ascending=False)
        fig_bar2 = px.bar(
            prof_data,
            x="professor",
            y="rating",
            labels={"professor": "교수", "rating": "평균 평점"},
            color="rating",
            color_continuous_scale=["#AEC6E8", "#4A6FA5"],
            range_y=[0, 5],
            text=prof_data["rating"].round(2)
        )
        fig_bar2.update_traces(textposition="outside")
        fig_bar2.update_layout(coloraxis_showscale=False, plot_bgcolor="white",
                               paper_bgcolor="white", yaxis=dict(gridcolor="#f0f0f0"))
        st.plotly_chart(fig_bar2, use_container_width=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("후기 키워드 빈도 TOP 15")
    all_reviews_da = " ".join(filtered["review"].dropna().tolist())
    if all_reviews_da.strip():
        nouns_da = extract_nouns(all_reviews_da)
        counter_da = Counter(nouns_da)
        top15 = counter_da.most_common(15)
    else:
        top15 = []

    if top15:
        kw_df = pd.DataFrame(top15, columns=["키워드", "빈도"])
        fig_kw = px.bar(
            kw_df,
            x="빈도",
            y="키워드",
            orientation="h",
            labels={"빈도": "출현 빈도", "키워드": "키워드"},
            color="빈도",
            color_continuous_scale=["#AEC6E8", "#4A6FA5"],
            text="빈도"
        )
        fig_kw.update_traces(textposition="outside")
        fig_kw.update_layout(
            yaxis=dict(autorange="reversed"),
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            xaxis=dict(gridcolor="#f0f0f0")
        )
        st.plotly_chart(fig_kw, use_container_width=True)
    else:
        st.info("키워드를 추출할 후기 데이터가 없습니다.")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("감성 분석")

    sentiment_counts = filtered["감성"].value_counts().reset_index()
    sentiment_counts.columns = ["감성", "건수"]

    total = sentiment_counts["건수"].sum()
    s1, s2, s3 = st.columns(3)
    for col, label, color in zip([s1, s2, s3], ["긍정", "부정", "중립"], ["#4A6FA5", "#e07070", "#aaaaaa"]):
        row = sentiment_counts[sentiment_counts["감성"] == label]
        count = int(row["건수"].values[0]) if not row.empty else 0
        pct = round(count / total * 100, 1) if total > 0 else 0
        col.markdown(f"""
        <div class='card' style='text-align:center'>
            <div style='font-size:15px; font-weight:600; color:{color}'>{label}</div>
            <div style='font-size:28px; font-weight:700; color:{color}; margin:6px 0'>{count}건</div>
            <div style='font-size:14px; color:#888'>{pct}%</div>
        </div>
        """, unsafe_allow_html=True)

    color_map = {"긍정": "#4A6FA5", "부정": "#e07070", "중립": "#aaaaaa"}
    fig_pie = px.pie(
        sentiment_counts,
        names="감성",
        values="건수",
        color="감성",
        color_discrete_map=color_map,
        hole=0.45
    )
    fig_pie.update_traces(textinfo="percent+label", textfont_size=14)
    fig_pie.update_layout(
        showlegend=True,
        paper_bgcolor="white",
        margin=dict(t=20, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("과목별 감성 분포")
    course_sentiment = filtered.groupby(["course", "감성"]).size().reset_index(name="건수")
    fig_cs = px.bar(
        course_sentiment,
        x="course",
        y="건수",
        color="감성",
        barmode="stack",
        labels={"course": "과목", "건수": "후기 수"},
        color_discrete_map=color_map
    )
    fig_cs.update_layout(plot_bgcolor="white", paper_bgcolor="white",
                         yaxis=dict(gridcolor="#f0f0f0"), xaxis=dict(showgrid=False))
    st.plotly_chart(fig_cs, use_container_width=True)

elif page == "키워드 분석":
    st.title("키워드 분석")
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("필터 선택")
    col1, col2 = st.columns(2)
    with col1:
        wc_course = st.selectbox("과목 선택", ["전체"] + sorted(df["course"].unique().tolist()), key="wc_course")
    with col2:
        wc_professor = st.selectbox("교수 선택", ["전체"] + sorted(df["professor"].unique().tolist()), key="wc_prof")

    wc_filtered = df.copy()
    if wc_course != "전체":
        wc_filtered = wc_filtered[wc_filtered["course"] == wc_course]
    if wc_professor != "전체":
        wc_filtered = wc_filtered[wc_filtered["professor"] == wc_professor]

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("워드클라우드")

    all_reviews = " ".join(wc_filtered["review"].dropna().tolist())

    if all_reviews.strip():
        nouns = extract_nouns(all_reviews)
        text = " ".join(nouns) if nouns else all_reviews
    else:
        text = ""

    font_path = get_font_path()
    if text.strip():
        wc = generate_wordcloud(text, font_path)
        fig_wc, ax = plt.subplots(figsize=(11, 5))
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig_wc)
        plt.close(fig_wc)
    else:
        st.info("워드클라우드를 생성할 데이터가 없습니다.")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("키워드 빈도 TOP 20")

    if all_reviews.strip():
        nouns_wc = extract_nouns(all_reviews)
        counter_wc = Counter(nouns_wc)
        top20 = counter_wc.most_common(20)
        if top20:
            kw_df2 = pd.DataFrame(top20, columns=["키워드", "빈도"])
            fig_kw2 = px.bar(
                kw_df2,
                x="빈도",
                y="키워드",
                orientation="h",
                labels={"빈도": "출현 빈도", "키워드": "키워드"},
                color="빈도",
                color_continuous_scale=["#AEC6E8", "#4A6FA5"],
                text="빈도"
            )
            fig_kw2.update_traces(textposition="outside")
            fig_kw2.update_layout(
                yaxis=dict(autorange="reversed"),
                coloraxis_showscale=False,
                plot_bgcolor="white",
                paper_bgcolor="white",
                xaxis=dict(gridcolor="#f0f0f0")
            )
            st.plotly_chart(fig_kw2, use_container_width=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("후기 목록")
    st.dataframe(
        wc_filtered[["course", "professor", "semester", "rating", "review"]].rename(columns={
            "course": "과목",
            "professor": "교수",
            "semester": "학기",
            "rating": "평점",
            "review": "후기"
        }),
        use_container_width=True
    )

elif page == "프로젝트 소개":
    st.title("프로젝트 소개")
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.subheader("과제 동기 및 배경")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class='card'>
            <div style='font-weight:700; font-size:16px; margin-bottom:10px'>현황 분석</div>
            한양대학교는 매 학기 강의평가 데이터를 수집하고 있으나, 단순 통계 수준에서만 활용되며 실질적 의사결정에 활용되기 어려운 형태로 존재합니다.
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='card'>
            <div style='font-weight:700; font-size:16px; margin-bottom:10px'>데이터 활용의 한계</div>
            에브리타임 등 온라인 커뮤니티의 수업 후기와 댓글 등 비정형 텍스트 데이터는 체계적 분석이 이루어지지 않아 강의 품질 개선에 활용되지 못하고 있습니다.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='card'>
        <div style='font-weight:700; font-size:16px; margin-bottom:10px'>개선 필요성</div>
        정량적 평가 데이터와 정성적 텍스트 데이터를 통합하여 다각도 분석이 가능한 시스템 개발이 요구됩니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("프로젝트 목적")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>01</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>다각도 강의 품질 분석</div>
            <div class='objective-desc'>강의평가 정량 데이터와 학생 후기 정성 데이터를 결합하여 강의 품질을 체계적으로 분석합니다.</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>02</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>개선점 도출</div>
            <div class='objective-desc'>교수 및 교과목별 강점과 개선 필요 영역을 명확히 식별하여 구체적인 개선 방향을 제시합니다.</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='card'>
            <div class='objective-num'>03</div>
            <hr style='margin:6px 0 10px 0; border-color:#e0e0e0'>
            <div class='objective-title'>직관적 시각화 대시보드</div>
            <div class='objective-desc'>학생들이 수강신청 시 실질적으로 참고할 수 있는 직관적이고 접근성 높은 시각화 시스템을 개발합니다.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("과제 수행 체계")
    st.markdown("""
    <div class='step-card'>
        <div style='font-weight:700; font-size:15px; margin-bottom:6px'>1단계 · 데이터 수집 및 전처리</div>
        <div style='color:#555; font-size:14px'>교무시스템 강의평가 데이터와 온라인 학생 후기 텍스트 수집, Python 기반 정제 작업 수행</div>
    </div>
    <div class='step-card'>
        <div style='font-weight:700; font-size:15px; margin-bottom:6px'>2단계 · 분석 모델 설계</div>
        <div style='color:#555; font-size:14px'>정량·정성 분석 모델 개발, NLP 기법 적용 키워드 추출, 감성 분석 실시</div>
    </div>
    <div class='step-card'>
        <div style='font-weight:700; font-size:15px; margin-bottom:6px'>3단계 · 시각화 시스템 구현</div>
        <div style='color:#555; font-size:14px'>Streamlit 기반 웹 대시보드 개발, 필터 및 그래프 출력 기능 구현</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("기대효과 및 향후 개선방향")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class='card'>
            <div style='font-weight:700; font-size:15px; margin-bottom:12px'>기대효과</div>
            <div style='margin-bottom:10px'>
                <div style='font-weight:600; color:#4A6FA5'>학생 의사결정 지원</div>
                <div style='font-size:13px; color:#555'>수강신청 시 활용 가능한 객관적 지표 제공</div>
            </div>
            <div style='margin-bottom:10px'>
                <div style='font-weight:600; color:#4A6FA5'>강의 품질 개선</div>
                <div style='font-size:13px; color:#555'>교수 및 학과의 구체적 개선 방향 도출</div>
            </div>
            <div>
                <div style='font-weight:600; color:#4A6FA5'>데이터 기반 교육 혁신</div>
                <div style='font-size:13px; color:#555'>학교 차원의 체계적 교육 개선 체계 구축</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='card'>
            <div style='font-weight:700; font-size:15px; margin-bottom:12px'>향후 개선방향</div>
            <div style='margin-bottom:10px'>
                <div style='font-weight:600; color:#4A6FA5'>데이터 규모 확대</div>
                <div style='font-size:13px; color:#555'>전 학과·전 학기 데이터 반영</div>
            </div>
            <div style='margin-bottom:10px'>
                <div style='font-weight:600; color:#4A6FA5'>NLP 모델 고도화</div>
                <div style='font-size:13px; color:#555'>KoBERT 등 발전된 모델 적용</div>
            </div>
            <div style='margin-bottom:10px'>
                <div style='font-weight:600; color:#4A6FA5'>모바일 UI 개발</div>
                <div style='font-size:13px; color:#555'>모바일 버전 추가 개발</div>
            </div>
            <div>
                <div style='font-weight:600; color:#4A6FA5'>추천 시스템 도입</div>
                <div style='font-size:13px; color:#555'>맞춤형 강의 추천 기능 검토</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    st.subheader("멘토링 및 프로젝트 전망")
    st.markdown("""
    <div class='card'>
        <div style='border-left: 3px solid #4A6FA5; padding-left: 16px; color:#444; line-height:1.8; margin-bottom:16px'>
        과제 진행 과정에서 기업 멘토와의 지속적인 의견 교류를 통해 프로젝트 방향성과 수행 절차를 점검하였습니다.
        데이터 분석 방식의 타당성과 결과 활용 가능성에 대한 전문적 조언을 얻어 과제의 완성도를 지속적으로 향상시키고 있습니다.
        </div>
        <hr style='border-color:#f0f0f0; margin: 12px 0'>
        <div style='margin-bottom:8px'><span style='font-weight:700'>향후 계획:</span> 멘토링 피드백을 반영하여 시스템 고도화를 진행하고, 실사용자 테스트를 통해 실질적 활용 가능성을 검증할 예정입니다.</div>
        <div><span style='font-weight:700'>기대 성과:</span> 본 시스템이 대학 교육 품질 향상의 실질적 도구로 자리잡아, 학생과 교수 모두에게 의미있는 가치를 제공할 것으로 기대합니다.</div>
    </div>
    """, unsafe_allow_html=True)
