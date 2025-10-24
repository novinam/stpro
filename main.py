import streamlit as st

# --- Page setup ---
st.set_page_config(page_title="Raha's Portfolio", layout="wide")

# --- Custom CSS ---
st.markdown("""
    <style>
    body {
        background-color: #fff7fb;
    }
    .stApp {
        font-family: "Poppins", sans-serif;
    }
    h1, h2, h3 {
        color: #ff6fa8;
    }
    img {
        border-radius: 20px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    }
    a {
        color: #ff6fa8 !important;
        text-decoration: none;
    }
    a:hover {
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("Hey there! 🌸 Welcome to my portfolio website!")
st.markdown("### I’m so happy you’re here 💕")

# --- Layout for intro ---
col1, col2 = st.columns([1.2, 1.8])

with col1:
    # 👇 جای عکس خودت اینجا مسیر بده
    st.image("images/raha.png", caption="This is me :)")  

with col2:
    st.markdown("""
    ### 💫 About Me  
    Hi! I'm **Reyhane Bahri**, but everyone calls me **Raha** 💕  
    I'm 22 years old and have a **Bachelor’s degree in Computer Software Engineering**.  

    I love turning ideas into real projects — coding, designing, and making things come to life on screen 💻  
    When I’m not programming, I enjoy sketching, listening to music, and of course, drinking coffee ☕.  

    This website is my little digital space to share my final university project and a few other fun creations ✨
    """)

st.divider()

# --- Skills Section ---
st.markdown("""
### 🧠 My Skills  
- 💻 **Languages:** Python, HTML, CSS  
- 🧩 **Frameworks & Tools:** Streamlit, GitHub  
- 🎨 **Design:** UI/UX Basics, Figma  
- 🤖 **Interests:** AI, Data Science, Web Apps  
""")

st.divider()

# --- Projects Section ---
st.markdown("## 🚀 My Projects")

col3, col4 = st.columns(2)

with col3:
    st.subheader("📝 To-Do List App")
    # 👇 جای عکس پروژه‌ات
    st.image("images/1.png", caption="To-Do List App Preview")  
    st.markdown("[🔗 View Source Code](https://github.com)")
    st.write("""
    My little productivity buddy — a To-Do List app that keeps me on track (and kinda cheers me up too!) 💕  
    Built with **love, logic, and lots of late-night coffee ☕**
    """)

with col4:
    st.subheader("💡 Project 2")
    # 👇 جای عکس پروژه دوم
    st.image("images/3.png", caption="Another cool project")  
    st.markdown("[🔗 View Source Code](https://github.com)")
    st.write("""
    Another one of my creative experiments!  
    This project helped me learn more about design, data, and development 🌈
    """)

st.divider()

# --- Contact Section ---
st.markdown("""
### 📬 Contact Me  
I'd love to connect with you! Whether it’s about tech, design, or collaboration 💌  
- 📧 **Email:** [rahabahri@example.com](mailto:rahabahri@example.com)  
- 💼 **LinkedIn:** [linkedin.com/in/rahabahri](https://linkedin.com)  
- 🐙 **GitHub:** [github.com/rahabahri](https://github.com)
""")

st.divider()
st.markdown("Made with ❤️ by **Raha**")
