
import streamlit as st

st.set_page_config(
    page_title="그린 리사이클",
    page_icon="♻️",
    layout="centered"
)

# 디자인
st.markdown("""
<style>
.stApp {
    background-color: #EAF5EC;
}
.main .block-container {
    max-width: 650px;
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #176B43;
}
.stButton > button {
    background-color: white;
    color: #176B43;
    border-radius: 15px;
    border: 1px solid #B8DCC2;
    height: 55px;
    width: 100%;
    font-weight: bold;
}
.stButton > button:hover {
    background-color: #D5EEDB;
    color: #176B43;
}
</style>
""", unsafe_allow_html=True)

# 분리배출 정보
tips = {
    "플라스틱": "내용물을 비우고 헹군 뒤 재질에 맞게 배출하세요.",
    "종이": "테이프와 이물질을 제거하고 물기에 젖지 않게 배출하세요.",
    "캔": "내용물을 비우고 가능한 경우 헹군 뒤 배출하세요.",
    "유리": "내용물을 비우고 유리병 수거함에 배출하세요.",
    "건전지·배터리": "일반쓰레기에 버리지 말고 전용 수거함에 배출하세요.",
    "전구·형광등": "깨지지 않도록 주의하고 전용 수거함에 배출하세요.",
    "전자제품": "폐가전 수거함이나 무상방문수거 서비스를 확인하세요.",
    "의류": "재사용 가능한 옷은 의류수거함에 배출하세요.",
    "음식물 쓰레기": "물기를 제거하고 지역 배출 기준에 따라 버리세요.",
    "일반 쓰레기": "재활용이 어려운 물건은 종량제봉투에 배출하세요."
}

# 물건 이름 사전
keywords = {
    "플라스틱": [
        "페트병", "플라스틱", "요구르트병",
        "샴푸통", "세제통", "플라스틱통"
    ],
    "종이": [
        "신문지", "종이컵", "종이상자",
        "택배상자", "책", "공책", "종이"
    ],
    "캔": [
        "음료수캔", "통조림", "알루미늄캔",
        "맥주캔", "음료캔"
    ],
    "유리": [
        "유리병", "맥주병", "소주병",
        "유리"
    ],
    "건전지·배터리": [
        "건전지", "배터리", "충전지",
        "AA건전지", "AAA건전지"
    ],
    "전구·형광등": [
        "형광등", "전구", "LED전구"
    ],
    "전자제품": [
        "휴대폰", "핸드폰", "충전기",
        "이어폰", "컴퓨터", "키보드",
        "마우스"
    ],
    "의류": [
        "옷", "바지", "티셔츠", "신발",
        "가방"
    ],
    "음식물 쓰레기": [
        "사과껍질", "바나나껍질",
        "음식물", "과일껍질"
    ],
    "일반 쓰레기": [
        "휴지", "기저귀", "깨진도자기",
        "칫솔"
    ]
}

# 제목
st.markdown("# ♻️ GREEN RECYCLE")
st.subheader("🌱 지구를 위한 작은 실천")
st.write("올바른 분리배출 방법을 간편하게 확인해 보세요!")

st.divider()

# 검색 기능
st.subheader("🔍 무엇을 버리시나요?")

item = st.text_input(
    "물건 이름 입력",
    placeholder="예: 페트병, 휴대폰, 건전지"
)

if st.button("🔍 분리배출 검색"):
    normalized = item.replace(" ", "").lower()
    found = False

    if not normalized:
        st.warning("물건 이름을 입력해 주세요!")

    else:
        for category, words in keywords.items():
            for word in words:
                if word.lower() in normalized:
                    st.session_state.selected = category
                    found = True
                    break

            if found:
                break

        if not found:
            st.session_state.pop("selected", None)
            st.warning(
                "검색 결과가 없습니다. 다른 이름으로 검색해 주세요."
            )

# 종류별 버튼
st.divider()
st.subheader("♻️ 분리배출 종류 선택")

categories = list(tips.keys())

emojis = [
    "🥤", "📄", "🥫", "🍾", "🔋",
    "💡", "🔌", "👕", "🍎", "🗑️"
]

for i in range(0, len(categories), 2):
    col1, col2 = st.columns(2)

    with col1:
        category = categories[i]
        if st.button(
            emojis[i] + " " + category,
            key="button_" + category
        ):
            st.session_state.selected = category

    if i + 1 < len(categories):
        with col2:
            category = categories[i + 1]
            if st.button(
                emojis[i + 1] + " " + category,
                key="button_" + category
            ):
                st.session_state.selected = category

# 검색 및 버튼 결과 표시
if "selected" in st.session_state:
    category = st.session_state.selected

    st.divider()
    st.subheader("📋 분리배출 방법")
    st.success("♻️ " + category)
    st.info(tips[category])

# 하단
st.divider()
st.caption("🌍 작은 실천이 지구를 지킵니다.")
