
import streamlit as st

# ==========================================
# 1. CẤU HÌNH WEBSITE
# ==========================================

st.set_page_config(
    page_title="Dear, you",
    page_icon="💕",
    layout="wide")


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
# 3. HÀM HIỂN THỊ DANH SÁCH LỰA CHỌN
# ==========================================

def show_choices(items, category, saved_list):

    cols = st.columns(3)

    for i, (emoji, name) in enumerate(items):

        with cols[i % 3]:

            selected = st.checkbox(
                f"{emoji} {name}",
                value=name in saved_list,
                key=f"{category}_{i}" )

            if selected and name not in saved_list:
                saved_list.append(name)

            elif not selected and name in saved_list:
                saved_list.remove(name)


# 4. MÀN HÌNH 0: OPENING
if st.session_state.step == 0:

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.title("Our Little Date 💗")

    st.write("")
    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button("BẮT ĐẦU ♡", use_container_width=True):

            st.session_state.step = 1
            st.rerun()


# 5. MÀN HÌNH 1: CHỌN ĐỊA ĐIỂM

elif st.session_state.step == 1:

    st.title("Cậu muốn đi đâu? 💗")
    st.write("Choose our next destination ♡")

    places = [ 
        ("🐠", "Thủy cung"),
        ("🎬", "Xem phim"),
        ("🎨", "Workshop"),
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
        ("🎨", "Tô tượng"),]

    show_choices(places, "place", st.session_state.places)

    st.divider()

    st.subheader("Địa điểm đã chọn")

    if st.session_state.places:
        st.success(", ".join(st.session_state.places))
    else:
        st.caption("Cậu chưa chọn địa điểm nào 💗")

    col1, col2 = st.columns(2)

    with col2:

        if st.button("Tiếp tục 💗", use_container_width=True):

            if st.session_state.places:
                st.session_state.step = 2
                st.rerun()
            else:
                st.warning("Cậu hãy chọn ít nhất một địa điểm nhé!")


# 6. MÀN HÌNH 2: CHỌN MÓN ĂN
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
        ("🥩", "Nướng"),]

    show_choices(foods, "food", st.session_state.foods)

    st.divider()

    st.subheader("Món ăn đã chọn")

    if st.session_state.foods:
        st.success(", ".join(st.session_state.foods))
    else:
        st.caption("Cậu chưa chọn món nào 💗")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Quay lại", use_container_width=True):
            st.session_state.step = 1
            st.rerun()

    with col2:

        if st.button("Tiếp tục 💗", use_container_width=True):

            if st.session_state.foods:
                st.session_state.step = 3
                st.rerun()
            else:
                st.warning("Cậu hãy chọn ít nhất một món nhé!")


# 7. MÀN HÌNH 3: CHỌN DESSERT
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

    show_choices(desserts, "dessert", st.session_state.desserts)

    st.divider()

    st.subheader("Dessert đã chọn")

    if st.session_state.desserts:
        st.success(", ".join(st.session_state.desserts))
    else:
        st.caption("Cậu chưa chọn món tráng miệng nào 💗")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Quay lại", use_container_width=True):
            st.session_state.step = 2
            st.rerun()

    with col2:

        if st.button("Tiếp tục 💗", use_container_width=True):

            if st.session_state.desserts:
                st.session_state.step = 4
                st.rerun()
            else:
                st.warning("Cậu hãy chọn ít nhất một món nhé!")


# ==========================================
# 8. MÀN HÌNH 4: CHỌN NGÀY
# ==========================================

elif st.session_state.step == 4:

    st.title("Pick a date 📅")
    st.write("Cậu muốn đi vào những ngày nào? ♡")

    selected_date = st.date_input(
        "Chọn ngày",
        key="date_picker"
    )

    if st.button("Thêm ngày 💗"):

        if selected_date not in st.session_state.dates:
            st.session_state.dates.append(selected_date)
            st.session_state.dates.sort()
            st.success("Đã thêm ngày!")
        else:
            st.warning("Ngày này đã được chọn rồi nhé!")

    st.divider()

    st.subheader("Những ngày đã chọn")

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
        st.caption("Cậu chưa chọn ngày nào 💗")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Quay lại", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

    with col2:

        if st.button("Hoàn thành 💗", use_container_width=True):

            if st.session_state.dates:
                st.session_state.step = 5
                st.rerun()
            else:
                st.warning("Cậu hãy chọn ít nhất một ngày nhé!")

# 9. MÀN HÌNH 5: THANK YOU

elif st.session_state.step == 5:

    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:
        st.title("💗 Our Little Date ♡")
        st.header("Cảm ơn cậu đã đồng ý đi chơi với tớ!")
        st.divider()

        _, content = st.columns([0.4, 4])

        with content:
            sections = [
                ("📍 Địa điểm", st.session_state.places),
                ("🍽️ Món ăn", st.session_state.foods),
                ("🍰 Dessert", st.session_state.desserts),
                ("📅 Ngày hẹn", [
                    d.strftime("%d/%m/%Y")
                    for d in st.session_state.dates
                ])
            ]

            for title, items in sections:
                st.title(title)
                for item in items:
                    st.subheader(f"♡ {item}")

        st.divider()
        st.header("💗 Tớ rất mong chờ buổi hẹn của chúng mình!")