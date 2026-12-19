
import streamlit as st

# ==========================================
# 1. CẤU HÌNH WEBSITE
# ==========================================

st.set_page_config(
    page_title="Dear, you",
    page_icon="💕",
    layout="wide"
)

# Giao diện
st.markdown("""
<style>
    .stApp {
        background-color: #fff9ed;
    }

    h1, h2, h3 {
        color: #bd6262;
        text-align: center;
    }

    p {
        color: #a66c70;
    }

    .stButton button {
        background-color: #f5d6d0;
        color: #a34f4f;
        border-radius: 20px;
        border: none;
        padding: 8px 20px;
    }

    div[data-testid="stCheckbox"] {
        background-color: #fff1ed;
        padding: 8px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. KHỞI TẠO DỮ LIỆU
# ==========================================

if "step" not in st.session_state:
    st.session_state.step = 0

if "places" not in st.session_state:
    st.session_state.places = []

if "foods" not in st.session_state:
    st.session_state.foods = []

if "desserts" not in st.session_state:
    st.session_state.desserts = []

if "dates" not in st.session_state:
    st.session_state.dates = []


# ==========================================
# MÀN HÌNH 0: OPENING
# ==========================================

if st.session_state.step == 0:

    st.write("")
    st.write("")
    st.write("")

    st.title("Our Little Date 💗")

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if st.button("BẮT ĐẦU ♡", use_container_width=True):
            st.session_state.step = 1
            st.rerun()

# ==========================================
# 3. MÀN HÌNH 1: CHỌN ĐỊA ĐIỂM
# ==========================================

elif st.session_state.step == 1:

    st.title("Cậu muốn đi đâu? 💗")
    st.write("Choose our next destination ♡")

    places = [
        ("🐠", "Thủy cung"),
        ("🎬", "Xem phim"),
        ("🎨", "Workshop"),
        ("🎵", "Music Box"),
        ("🎮", "PS5"),
        ("🛍️", "Trung tâm thương mại"),
        ("🦁", "Sở thú"),
        ("🎳", "Bowling"),
        ("🎤", "Music box"),
        ("🌳", "Công viên"),
        ("📚", "Nhà sách"),
        ("🧩", "Board game"),
        ("🎯", "Arcade"),
        ("🏸", "Cầu lông"),
        ("🎨", "Tô tượng"),
    ]

    cols = st.columns(3)

    for i, (emoji, name) in enumerate(places):

        with cols[i % 3]:

            selected = st.checkbox(
                f"{emoji} {name}",
                key=f"place_{i}"
            )

            if selected and name not in st.session_state.places:
                st.session_state.places.append(name)

            elif not selected and name in st.session_state.places:
                st.session_state.places.remove(name)

    st.write("### Địa điểm đã chọn:")

    if st.session_state.places:
        st.success(", ".join(st.session_state.places))
    else:
        st.write("Cậu chưa chọn địa điểm nào 💗")

    if st.button("Tiếp tục 💗"):

        if st.session_state.places:
            st.session_state.step = 2
            st.rerun()

        else:
            st.warning("Cậu hãy chọn ít nhất một địa điểm nhé!")


# ==========================================
# 4. MÀN HÌNH 2: CHỌN MÓN ĂN
# ==========================================

elif st.session_state.step == 2:

    st.title("Cậu muốn ăn món gì? 🍽️")
    st.write("Cậu có thể chọn nhiều món nhé ♡")

    foods = [
        ("🥘", "Bánh mì chảo"),
        ("🍜", "Bún"),
        ("🍝", "Mì trộn"),
        ("🍲", "Phở"),
        ("🍛", "Cơm tấm"),
        ("🍗", "Gà rán"),
        ("🍕", "Pizza"),
        ("🍔", "Hamburger"),
        ("🥩", "Bò bít tết"),
        ("🌶️", "Mì cay"),
        ("🍲", "Lẩu"),
        ("🌮", "Tacos"),
        ("🍝", "Mì Ý"),
        ("🍚", "Cơm gà"),
        ("🍜", "Bún bò Huế"),
        ("🥩", "Nướng"),
    ]

    cols = st.columns(3)

    for i, (emoji, name) in enumerate(foods):

        with cols[i % 3]:

            selected = st.checkbox(
                f"{emoji} {name}",
                key=f"food_{i}"
            )

            if selected and name not in st.session_state.foods:
                st.session_state.foods.append(name)

            elif not selected and name in st.session_state.foods:
                st.session_state.foods.remove(name)

    st.write("### Món ăn đã chọn:")

    if st.session_state.foods:
        st.success(", ".join(st.session_state.foods))
    else:
        st.write("Cậu chưa chọn món nào 💗")

    if st.button("Tiếp tục 💗"):

        if st.session_state.foods:
            st.session_state.step = 3
            st.rerun()

        else:
            st.warning("Cậu hãy chọn ít nhất một món nhé!")


# ==========================================
# 5. MÀN HÌNH 3: CHỌN DESSERT
# ==========================================

elif st.session_state.step == 3:

    st.title("Something sweet? 🍰")
    st.write("Cậu thích món tráng miệng nào? ♡")

    desserts = [
        ("🧋", "Trà sữa"),
        ("🥤", "Nước ép"),
        ("🍦", "Kem"),
        ("🍰", "Bánh ngọt"),
        ("🍫", "Chocolate"),
        ("🍵", "Matcha"),
        ("🍧", "Bingsu"),
        ("🍮", "Pudding"),
        ("🍰", "Tiramisu"),
        ("🍡", "Mochi"),
        ("🥥", "Chè dừa"),
    ]

    cols = st.columns(3)

    for i, (emoji, name) in enumerate(desserts):

        with cols[i % 3]:

            selected = st.checkbox(
                f"{emoji} {name}",
                key=f"dessert_{i}"
            )

            if selected and name not in st.session_state.desserts:
                st.session_state.desserts.append(name)

            elif not selected and name in st.session_state.desserts:
                st.session_state.desserts.remove(name)

    st.write("### Dessert đã chọn:")

    if st.session_state.desserts:
        st.success(", ".join(st.session_state.desserts))
    else:
        st.write("Cậu chưa chọn món tráng miệng nào 💗")

    if st.button("Tiếp tục 💗"):

        if st.session_state.desserts:
            st.session_state.step = 4
            st.rerun()

        else:
            st.warning("Cậu hãy chọn ít nhất một món nhé!")


# ==========================================
# 6. MÀN HÌNH 4: CHỌN NGÀY
# ==========================================

elif st.session_state.step == 4:

    st.title("Pick a date 📅")
    st.write("Cậu muốn đi vào những ngày nào? ♡")

    selected_date = st.date_input(
        "Chọn ngày",
        value="today",
        key="date_picker"
    )

    if st.button("Thêm ngày 💗"):

        if selected_date not in st.session_state.dates:
            st.session_state.dates.append(selected_date)
            st.session_state.dates.sort()
            st.success("Đã thêm ngày!")
        else:
            st.warning("Ngày này đã được chọn rồi nhé!")

    st.write("### Những ngày đã chọn:")

    if st.session_state.dates:

        for date in st.session_state.dates:

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"💗 {date.strftime('%d/%m/%Y')}")

            with col2:

                if st.button("Xóa", key=f"delete_{date}"):
                    st.session_state.dates.remove(date)
                    st.rerun()

    else:
        st.write("Cậu chưa chọn ngày nào 💗")

    if st.button("Hoàn thành 💗"):

        if st.session_state.dates:
            st.session_state.step = 5
            st.rerun()

        else:
            st.warning("Cậu hãy chọn ít nhất một ngày nhé!")


# ==========================================
# 7. MÀN HÌNH 5: THANK YOU
# ==========================================

elif st.session_state.step == 5:

    st.write("")
    st.title("💗 Our Little Date ♡")

    st.header("Cảm ơn cậu đã đồng ý đi chơi với tớ!")

    st.divider()

    # ĐỊA ĐIỂM
    st.title("📍 Địa điểm")

    for place in st.session_state.places:
        st.subheader(f"♡ {place}")

    st.write("")

    # MÓN ĂN
    st.title("🍽️ Món ăn")

    for food in st.session_state.foods:
        st.subheader(f"♡ {food}")

    st.write("")

    # DESSERT
    st.title("🍰 Dessert")

    for dessert in st.session_state.desserts:
        st.subheader(f"♡ {dessert}")

    st.write("")

    # NGÀY HẸN
    st.title("📅 Ngày hẹn")

    for date in st.session_state.dates:
        st.subheader(f"♡ {date.strftime('%d/%m/%Y')}")

    st.divider()

    st.write("")
    st.write("")

    # LỜI NHẮN CUỐI
    st.title("💗 Tớ rất mong chờ buổi hẹn của chúng mình!")