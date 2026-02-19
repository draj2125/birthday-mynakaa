import streamlit as st

st.set_page_config(page_title="For Mynakaa 💖", page_icon="🎂")

# --- Individual photo files ---
photos = [
    "img1.jpeg",
    "img2.jpeg",
    "img3.jpeg",
    "img4.jpeg",
    "img5.jpeg",
]

st.title("💌 A Special Surprise")

if "opened" not in st.session_state:
    st.session_state.opened = False

if "show_photos" not in st.session_state:
    st.session_state.show_photos = False


# 🎁 First button
if not st.session_state.opened:
    if st.button("Open your gift 🎁"):
        st.session_state.opened = True
        st.balloons()


# 🎉 Birthday message
if st.session_state.opened:
    st.markdown(
        "<h1 style='text-align:center; color:#ff4b6e;'>🎉 HAPPY BIRTHDAY MYNAKAA 🎂💖</h1>",
        unsafe_allow_html=True
    )

    if st.button("See our photos 📸"):
        st.session_state.show_photos = True


# 📸 Photo gallery
if st.session_state.show_photos:
    st.write("## 📸 Our Memories")

    cols = st.columns(2)

    for i, photo in enumerate(photos):
        with cols[i % 2]:
            st.image(photo, use_container_width=True)
