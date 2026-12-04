
import tkinter as tk

# 앱 설정
window = tk.Tk()
window.title("Green Recycle")
window.geometry("390x780")
window.configure(bg="#EAF5EC")
window.resizable(False, False)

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

# 상단 디자인
header = tk.Frame(window, bg="#176B43", height=145)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="♻️ GREEN RECYCLE",
    font=("맑은 고딕", 19, "bold"),
    bg="#176B43",
    fg="white"
).pack(pady=(18, 5))

tk.Label(
    header,
    text="지구를 위한 작은 실천 🌱",
    font=("맑은 고딕", 12, "bold"),
    bg="#176B43",
    fg="white"
).pack()

tk.Label(
    header,
    text="올바른 분리배출을 시작해 보세요!",
    font=("맑은 고딕", 9),
    bg="#176B43",
    fg="#D8F0DF"
).pack(pady=5)

# 검색 카드
search_card = tk.Frame(window, bg="white")
search_card.pack(fill="x", padx=18, pady=15)

tk.Label(
    search_card,
    text="🔍 무엇을 버리시나요?",
    font=("맑은 고딕", 13, "bold"),
    bg="white",
    fg="#176B43"
).pack(pady=(13, 8))

entry = tk.Entry(
    search_card,
    font=("맑은 고딕", 11),
    width=29,
    relief="solid",
    bd=1
)
entry.pack(ipady=8, padx=12)

# 결과 표시
result_label = tk.Label(
    search_card,
    text="물건을 검색하거나 종류를 선택하세요!",
    font=("맑은 고딕", 10),
    bg="#F0F7F1",
    fg="#176B43",
    wraplength=300,
    justify="center",
    height=4
)
result_label.pack(fill="x", padx=12, pady=10)

# 결과 출력
def show_result(category):
    result_label.config(
        text="♻️ " + category + "\n\n" + tips[category]
    )

# 검색
def search():
    item = entry.get().strip().replace(" ", "")

    if not item:
        result_label.config(text="물건 이름을 입력해 주세요!")
        return

    keywords = {
        "플라스틱": ["페트병", "플라스틱", "요구르트병", "샴푸통"],
        "종이": ["신문지", "종이컵", "종이상자", "택배상자", "책"],
        "캔": ["음료수캔", "통조림", "알루미늄캔"],
        "유리": ["유리병", "맥주병", "소주병"],
        "건전지·배터리": ["건전지", "배터리", "충전지"],
        "전구·형광등": ["형광등", "전구", "LED전구"],
        "전자제품": ["휴대폰", "핸드폰", "충전기", "이어폰", "컴퓨터"],
        "의류": ["옷", "바지", "티셔츠", "신발"],
        "음식물 쓰레기": ["사과껍질", "바나나껍질", "음식물", "과일껍질"],
        "일반 쓰레기": ["휴지", "기저귀", "깨진도자기"]
    }

    for category, words in keywords.items():
        for word in words:
            if word in item:
                show_result(category)
                return

    result_label.config(
        text="검색 결과가 없습니다.\n다른 이름으로 검색해 주세요."
    )

tk.Button(
    search_card,
    text="분리배출 검색",
    command=search,
    bg="#24834A",
    fg="white",
    font=("맑은 고딕", 11, "bold"),
    relief="flat",
    cursor="hand2"
).pack(fill="x", padx=12, pady=(0, 13), ipady=7)

# 종류별 메뉴
tk.Label(
    window,
    text="♻️ 분리배출 종류",
    font=("맑은 고딕", 15, "bold"),
    bg="#EAF5EC",
    fg="#176B43"
).pack(pady=5)

categories = [
    ("🥤 플라스틱", "플라스틱"),
    ("📄 종이", "종이"),
    ("🥫 캔", "캔"),
    ("🍾 유리", "유리"),
    ("🔋 건전지·배터리", "건전지·배터리"),
    ("💡 전구·형광등", "전구·형광등"),
    ("🔌 전자제품", "전자제품"),
    ("👕 의류", "의류"),
    ("🍎 음식물 쓰레기", "음식물 쓰레기"),
    ("🗑️ 일반 쓰레기", "일반 쓰레기")
]

menu = tk.Frame(window, bg="#EAF5EC")
menu.pack(pady=8)

for i, (label, category) in enumerate(categories):
    button = tk.Button(
        menu,
        text=label,
        font=("맑은 고딕", 9, "bold"),
        bg="white",
        fg="#237A43",
        width=17,
        height=2,
        relief="flat",
        cursor="hand2",
        command=lambda c=category: show_result(c)
    )
    button.grid(row=i // 2, column=i % 2, padx=5, pady=4)

# 하단 문구
tk.Label(
    window,
    text="🌱 작은 분리배출이 큰 환경 보호가 됩니다.",
    font=("맑은 고딕", 8),
    bg="#EAF5EC",
    fg="#52745C"
).pack(pady=8)

window.mainloop()
