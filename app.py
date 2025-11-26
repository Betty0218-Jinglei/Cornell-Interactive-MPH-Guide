import streamlit as st

# ==============================
# 页面基础配置
# ==============================
st.set_page_config(
    page_title="Interactive MPH Guide",
    page_icon="🎓",
    layout="centered"
)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #e8caca;   
    }
    </style>
    """,
    unsafe_allow_html=True
)
# ==============================
# 全局步骤列表（按你最终的流程来）
# 0: Intro
# 1: Background
# 2: Image 1
# 3: News Image 1
# 4: News Image 2
# 5: Interests
# 6: Goals
# 7: Recommendation
# ==============================
STEPS = [
    "Welcome",
    "Background",
    "Interest Image",
    "News Theme 1",
    "News Theme 2",
    "Interests",
    "Goals",
    "Recommendation",
]

# ==============================
# 初始化 session_state
# ==============================
def init_state():
    st.session_state.setdefault("step", 0)
    st.session_state.setdefault("background", None)
    st.session_state.setdefault("selected_track", None)
    st.session_state.setdefault("selected_news", None)
    st.session_state.setdefault("selected_news2", None)
    st.session_state.setdefault("interests", [])
    st.session_state.setdefault("goals", [])
init_state()
# ==============================
# 导航函数（只改 step，不做别的）
# ==============================
def goto(step: int):
    """跳到指定步骤（0~len(STEPS)-1）"""
    step = max(0, min(step, len(STEPS) - 1))  # 防止越界
    st.session_state.step = step

def reset():
    """重置所有状态，并回到 Step 0"""
    for key in ["step", "background", "selected_track",
                "selected_news", "selected_news2",
                "interests", "goals"]:
        st.session_state.pop(key, None)
    st.session_state.step = 0


# ==============================
# 页面标题 & 进度条（对所有 step 通用）
# ==============================
import base64

def load_image_base64(path):
    with open(path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

logo_base64 = load_image_base64("images/cornell logo.png")

st.markdown(
    f"""
    <div style="display: flex; align-items: center;">
        <img src="data:image/png;base64,{logo_base64}" width="55" style="margin-right: 12px;">
        <h1 style="margin: 0;">Interactive MPH Guide</h1>
    </div>
    """,
    unsafe_allow_html=True
)
st.caption("Click through each step to receive a personalized concentration recommendation.")

# 当前 step
current_step = st.session_state.step

# 进度值：0 ~ 1 之间
progress_value = current_step / (len(STEPS) - 1)
st.progress(progress_value)

# 显示 Step x of y 文本
st.markdown(
    f"**Step {current_step + 1} of {len(STEPS)}: "
    f"{STEPS[current_step]}**"
)



# ------------------------------
# Step 0: Introduction
# ------------------------------
if st.session_state.step == 0:
    st.header("📘 About This Tool")
    st.markdown("""
Welcome to the **Cornell MPH Concentration Explorer**! 🎓

This short interactive guide will help you discover which MPH concentration best matches your **interests**, **career goals**, and **experiences**.  
It also helps you better understand the MPH program and its **four unique tracks**.

---

### 🕹️ How It Works
- ⏱️ **Duration:** Just **3–5 minutes**
- 🎯 **Output:** A personalized MPH track recommendation
- 📊 **Data:** Anonymous, for educational use only
- 💡 **Tip:** Choose what genuinely interests you — there are no wrong answers!

---

Click **Start ➜** when you're ready to begin.
""")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Start ➜", key="start_intro"):
            goto(1)   # 👉 一次点击 → 直接进入 Step 1



# ------------------------------
# Step 1: Background
# ------------------------------
elif st.session_state.step == 1:
    st.header("Your Background")

    options = [
        "Undergraduate", 
        "Graduate/Professional", 
        "Medical Student",
        "Working Professional", 
        "Other"
    ]

    current_bg = st.session_state.background
    default_index = options.index(current_bg) if current_bg in options else 0

    background = st.radio(
        "Please select your academic or professional background:",
        options,
        index=default_index
    )

    if background != st.session_state.background:
        st.session_state.background = background

    col1, col2, col3 = st.columns(3)

    # 🔙 Back → 回到 Step 0
    with col1:
        st.button("⬅️ Back", on_click=lambda: goto(0), key="back_from_bg")

    # ➡️ Next → 跳到 Step 2
    with col2:
        if st.button("Next ➜", key="next_background"):
            if not st.session_state.background:
                st.warning("Please select your background first.")
            else:
                goto(2)

    # Reset
    with col3:
        st.button("Reset 🔄", on_click=reset, key="reset_background")


# ------------------------------
# Step 2: Choose Your Interest Area (Images)
# ------------------------------

elif st.session_state.step == 2:
    st.header("🌿 Choose Your Interest Area")
    st.subheader("Which image are you most drawn to?")
    st.caption("Follow your intuition — click one image to continue 🌱")

    image_paths = {
        "Environment, Climate & Health": {
            "img": "images/ECH.png",
            "desc": "People testing water quality"
        },
        "Emergency Preparedness & Management": {
            "img": "images/EP.png",
            "desc": "Staff monitoring emergency operations"
        },
        "Food Systems & Health": {
            "img": "images/FS.png",
            "desc": "People working in a greenhouse on food production"
        },
        "Infectious Disease Epidemiology": {
            "img": "images/IDE.png",
            "desc": "Researchers conducting lab testing"
        }
    }

    cols = st.columns(4)

    for i, (track, item) in enumerate(image_paths.items()):
        with cols[i]:
            # 点击图片按钮
            if st.button(" ", key=f"img_step2_{i}"):
                st.session_state.selected_track = track
                goto(3)

            # 显示图片
            st.image(item["img"], use_container_width=True)

            # 显示一句简短说明（只说在干什么）
            st.markdown(
                f"<p style='text-align:center; font-size:13px; color:gray; margin-top:4px;'>{item['desc']}</p>",
                unsafe_allow_html=True
            )

    st.button("⬅️ Back", on_click=lambda: goto(1))







# ------------------------------
# Step 3: Choose News Theme (Images + Titles)
# ------------------------------
elif st.session_state.step == 3:
    st.header("📰 Choose a News Theme")
    st.subheader("Which news topic catches your attention? ✏️")
    st.caption("Each article reflects one concentration area — follow your curiosity 🌟")

    news_images = {
        "Environment, Climate & Health": {
            "img": "images/ECH-Wildfire smoke, outdoor air pollution.png",
            "title": "Wildfire smoke, outdoor air pollution"
        },
        "Emergency Preparedness & Management": {
            "img": "images/EP-Crisis communication course provides new tools to state health officials.png",
            "title": "Crisis communication course provides new tools to state health officials"
        },
        "Food Systems & Health": {
            "img": "images/FS-samll fish offer better nutrition and lower environmental cost.png",
            "title": "Small fish offer better nutrition and lower environmental cost"
        },
        "Infectious Disease Epidemiology": {
            "img": "images/IDE- Dengue-transmitting mosquitos spread from cities to villages in Amazon.png",
            "title": "Dengue-transmitting mosquitos spreading in the Amazon"
        }
    }

    cols = st.columns(4)
    for i, (track, item) in enumerate(news_images.items()):
        with cols[i]:
            # 点击图片按钮
            if st.button(" ", key=f"news_step3_{i}"):
                st.session_state.selected_news = track
                goto(4)

            # 显示图片
            st.image(item["img"], use_container_width=True)
            # 显示标题（保持原文）
            st.markdown(
                f"<p style='text-align:center; font-size:14px; color:gray; margin-top:-8px;'>{item['title']}</p>",
                unsafe_allow_html=True
            )

    st.button("⬅️ Back", on_click=lambda: goto(2))





# ------------------------------
# Step 4: Choose Another News Theme (Images + Titles)
# ------------------------------
elif st.session_state.step == 4:
    st.header("📰 Choose Another News Theme")
    st.subheader("Which additional news topic catches your attention? 🔍")
    st.caption("Each article reflects one concentration area — explore freely 🌈")

    more_news_images = {
        "Environment, Climate & Health": {
            "img": "images/ECH-wildlife conservation gets down to business.png",
            "title": "Wildlife conservation efforts get down to business",
        },
        "Emergency Preparedness & Management": {
            "img": "images/EP- Cornell University experts provide guide for heat emergency readiness.png",
            "title": "Cornell experts provide guide for heat emergency readiness",
        },
        "Food Systems & Health": {
            "img": "images/FS-what kind of seafood should I eat.png",
            "title": "What kind of seafood should I eat?",
        },
        "Infectious Disease Epidemiology": {
            "img": "images/IDE-How to prevent next pademic.png",
            "title": "How to prevent the next pandemic",
        },
    }

    cols = st.columns(4)
    for i, (track, item) in enumerate(more_news_images.items()):
        with cols[i]:
            # 点击图片按钮
            if st.button(" ", key=f"news_step4_{i}"):
                st.session_state.selected_news2 = track
                goto(5)

            # 显示图片
            st.image(item["img"], use_container_width=True)
            # 显示标题
            st.markdown(
                f"<p style='text-align:center; font-size:14px; color:gray; margin-top:-8px;'>{item['title']}</p>",
                unsafe_allow_html=True
            )

    st.button("⬅️ Back", on_click=lambda: goto(3))


# ------------------------------
# Step 5: Interests
# ------------------------------
elif st.session_state.step == 5:
    st.header("🌟 Your Interests")

    st.write("Select all the topics and activities that interest you — don’t overthink it! 💭")

    topics = [
        "🌿 Climate change & environment",
        "🍃 Nature, ecosystems, outdoor topics",
        "📢 Crisis communication & preparedness",
        "🚨 Emergencies & disaster situations",
        "🍎 Healthy food & nutrition",
        "📊 Epidemiology & data patterns",
        "🌾 Sustainable farming & food systems",
        "🦠 Infectious diseases & outbreaks",
    ]

    # 初始值
    if st.session_state.interests is None:
        st.session_state.interests = []

    selected = []
    for t in topics:
        if st.checkbox(t, value=(t in st.session_state.interests)):
            selected.append(t)

    st.session_state.interests = selected

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅️ Back"):
            goto(4)

    with col2:
        if st.button("Next ➜"):
            if not st.session_state.interests:
                st.warning("Please select at least one interest.")
            else:
                goto(6)




# ------------------------------
# Step 6: Goals
# ------------------------------
elif st.session_state.step == 6:
    st.header("Your Career Goals")
    st.write("Select the areas or roles you see yourself pursuing in the future:")

    options = [
        "🌿 Climate and environmental health",
        "🌎 Sustainability and planetary health",
        "🚨 Emergency and disaster management",
        "🧭 Community resilience and crisis response",
        "🥗 Nutrition and food systems work",
        "🍎 Healthy food access or food security",
        "📊 Data analysis and program evaluation",
        "🧫 Infectious disease surveillance",
        "🧮 Epidemiology and data investigation",
        "🤝 Community health and engagement",
        "🏛️ Health policy and public leadership",
        "🗣️ Health communication and education",
        "⚖️ Health equity and social justice",
        "🤲 Humanitarian or nonprofit roles"
    ]

    if st.session_state.goals is None:
        st.session_state.goals = []

    # 将选项切成两列
    mid = len(options) // 2
    col_left, col_right = st.columns(2)

    selected = []

    # 左列选项
    with col_left:
        for g in options[:mid]:
            if st.checkbox(g, value=(g in st.session_state.goals)):
                selected.append(g)

    # 右列选项
    with col_right:
        for g in options[mid:]:
            if st.checkbox(g, value=(g in st.session_state.goals)):
                selected.append(g)

    # 保存选择结果
    st.session_state.goals = selected

    # 导航按钮
    col1, col2, col3 = st.columns(3)

    with col1:
        st.button("⬅️ Back", on_click=lambda: goto(5))

    with col2:
        if st.button("Get Recommendation ✅", key="next_goals"):
            if not st.session_state.goals:
                st.warning("Select at least one goal.")
            else:
                goto(7)

    with col3:
        st.button("Reset 🔄", on_click=reset)




# ------------------------------
# Step 7: Recommendation
# ------------------------------
elif st.session_state.step == 7:
    st.header("Your Personalized Recommendation")

    # ======================================================
    # 1️⃣ Concentration Information
    # ======================================================
    track_info = {
        "Food Systems & Health": {
            "desc": (
                "This track explores how food production, distribution, and consumption "
                "affect population health and sustainability."
            ),
            "courses": [
                "Food Systems & Health",
                "Public Health Nutrition",
                "Food Systems Approaches to Food Safety"
            ],
            "careers": (
                "Careers in food policy, nutrition programs, sustainable agriculture, "
                "and government or nonprofit food agencies."
            ),
            "link": "https://publichealth.cornell.edu/curriculum/concentrations/food-systems-and-health/"
        },
        "Infectious Disease Epidemiology": {
            "desc": (
                "This track focuses on outbreak investigation, epidemiologic modeling, "
                "and surveillance systems for disease prevention."
            ),
            "courses": [
                "Principles of Infectious Disease for Public Health",
                "Advanced Epidemiologic Methods",
                "Applied Epidemiology: Disease Surveillance & Outbreak Response"
            ],
            "careers": (
                "Careers in CDC, WHO, state health departments, outbreak response, "
                "and epidemiologic research."
            ),
            "link": "https://publichealth.cornell.edu/curriculum/concentrations/infectious-disease-epidemiology/"
        },
        "Emergency Preparedness & Management": {
            "desc": (
                "This track prepares students for leadership roles in crisis response, "
                "disaster management, and community resilience."
            ),
            "courses": [
                "Public Health & Emergency Management",
                "Disaster Policy & Politics",
                "Crisis & Emergency Risk Communication",
                "Vulnerability Analysis & Hazard Mitigation"
            ],
            "careers": (
                "Careers in FEMA, Red Cross, emergency management, humanitarian relief, "
                "and crisis leadership."
            ),
            "link": "https://publichealth.cornell.edu/curriculum/concentrations/epm/"
        },
        "Environment, Climate & Health": {
            "desc": (
                "This track examines environmental change, climate impacts, and population health, "
                "with emphasis on sustainability and environmental justice."
            ),
            "courses": [
                "Planetary Health",
                "Health, Wellbeing & the Environment",
                "Health Impact Assessment",
                "Leading Change for Health Equity, Sustainability & Justice"
            ],
            "careers": (
                "Careers in environmental health, climate policy, sustainability consulting, "
                "and global environmental advocacy."
            ),
            "link": "https://publichealth.cornell.edu/curriculum/concentrations/ech/"
        }
    }

    # ======================================================
    # 2️⃣ Recommendation Engine
    # ======================================================
    def recommend_track(background, interests, goals):
        """Use simplified Interests + Goals + Image selections to recommend MPH track."""

        selected_imgs = [
            st.session_state.get("selected_track"),
            st.session_state.get("selected_news"),
            st.session_state.get("selected_track_final")
        ]
        selected_imgs = [s for s in selected_imgs if s]

        interests = [i.lower() for i in (interests or [])]
        goals = [g.lower() for g in (goals or [])]
        text = " ".join(interests + goals)

        keywords = {
            "Food Systems & Health": ["food", "nutrition", "diet", "agriculture", "access", "sustainable"],
            "Infectious Disease Epidemiology": ["infectious", "disease", "pathogen", "surveillance", "data", "epidemiology"],
            "Emergency Preparedness & Management": ["emergency", "disaster", "response", "crisis", "resilience", "risk"],
            "Environment, Climate & Health": ["climate", "environment", "planet", "sustainability", "green", "ecosystem"]
        }

        scores = {track: 0 for track in keywords}

        for track, kw_list in keywords.items():
            for kw in kw_list:
                if kw in text:
                    scores[track] += 1

        for img_track in selected_imgs:
            if img_track in scores:
                scores[img_track] += 3

        max_score = max(scores.values())
        matched = [t for t, s in scores.items() if s == max_score and s > 0]

        if max_score == 0:
            return (
                "Generalist / Explore",
                "Your interests span multiple domains — explore electives across all four tracks.",
                "https://publichealth.cornell.edu/programs/master-of-public-health/"
            )

        if len(matched) == 1:
            t = matched[0]
            reasons = {
                "Food Systems & Health": "Your interests point strongly toward nutrition, food systems, or sustainable agriculture.",
                "Infectious Disease Epidemiology": "You show strong alignment with disease prevention, epidemiology, or data-driven public health.",
                "Emergency Preparedness & Management": "Your choices emphasize crisis response, resilience, and emergency leadership.",
                "Environment, Climate & Health": "Your interests reflect a passion for climate, sustainability, and environmental health."
            }
            return t, reasons[t], track_info[t]["link"]

        # 多个 track 同分时（例如 2 个）
        if len(matched) > 1:
            track_title = " + ".join(matched)

    # 让推荐结果格式更清晰 —— 分成两行显示
        detailed_reason = (
            "Your interests strongly connect with multiple MPH tracks:\n\n"
            + "\n".join([f"🔹 **{t}**" for t in matched])
            + "\n\nYou may benefit from exploring coursework in both areas."
        )

        return (
            track_title,
            detailed_reason,
            "https://publichealth.cornell.edu/programs/master-of-public-health/"
        )


    # ======================================================
    # 3️⃣ Generate Result
    # ======================================================
    track, reason, link = recommend_track(
        st.session_state.background,
        st.session_state.interests,
        st.session_state.goals
    )

    # ======================================================
    # 4️⃣ Display Main Recommendation
    # ======================================================
    st.success(f"**🎯 Recommended Track: {track}**")
    st.write(reason)

    info = track_info.get(track)
    if info:
        st.subheader(f"About the {track} Track")
        st.markdown(f"**Overview:** {info['desc']}")
        st.markdown(f"**Sample Courses:** {', '.join(info['courses'])}")
        st.markdown(f"**Career Pathways:** {info['careers']}")
        st.link_button("Visit Official MPH Page", info["link"])

    # ======================================================
    # ⭐ NEW: Accelerated MPH Program Eligibility
    # ======================================================
    accel_eligible_backgrounds = ["Working Professional", "Other", "Graduate/Professional"]

    if st.session_state.background in accel_eligible_backgrounds:
        st.info("""
        ### 🎓 Accelerated MPH (12-Month Program)
        You appear to meet the general eligibility for Cornell's accelerated MPH program.  
        This option is ideal for applicants with **advanced health-related degrees**  
        (MD, DVM, DDS, etc.) or **2+ years of substantial public health experience**.  

        👉 **This program begins in the Summer term only.**  
        
        For details, visit the official FAQ page:
        [Accelerated MPH Program →](https://publichealth.cornell.edu/curriculum/coursework/)
        """)

    # ======================================================
    # 5️⃣ Explore All Tracks
    # ======================================================
    with st.expander("🔍 Explore All MPH Tracks"):
        for t, d in track_info.items():
            st.markdown(f"### {t}")
            st.markdown(f"**Overview:** {d['desc']}")
            st.markdown(f"**Courses:** {', '.join(d['courses'])}")
            st.markdown(f"**Careers:** {d['careers']}")
            st.markdown(f"[Official Page →]({d['link']})")
            st.divider()

    # ======================================================
    # 6️⃣ Summary
    # ======================================================
    selected_imgs = [
        st.session_state.get("selected_track"),
        st.session_state.get("selected_news"),
        st.session_state.get("selected_track_final")
    ]
    selected_imgs = [s for s in selected_imgs if s]

    with st.expander("Summary of Your Inputs"):
        st.markdown(f"""
        - **Background:** {st.session_state.background}  
        - **Interests:** {", ".join(st.session_state.interests)}  
        - **Goals:** {", ".join(st.session_state.goals)}  
        - **Image Selections:** {", ".join(selected_imgs) if selected_imgs else "N/A"}  
        """)

    # ======================================================
    # 7️⃣ FAQ Link
    # ======================================================
    st.markdown("""
    ---
    💡 **Still have questions?**  
    Visit the Cornell MPH FAQ page for more information:  
    👉 [Cornell MPH FAQ →](https://publichealth.cornell.edu/prospectivestudents/cornell-mph-program-faq/)
                            
    """)
    st.markdown("""
    📞 **Program Contact**
    For further questions, please contact:  cornellmph@cornell.edu, 607.253.4390.
    """)

        # ======================================================
    # 8️⃣ Social Media (Three-column icon layout)
    # ======================================================
    st.markdown("---")
    st.subheader("📢 Connect With Cornell MPH")

    social_media = {
        "Facebook": {
            "url": "https://www.facebook.com/CornellMPH/",
            "icon": "https://cdn.jsdelivr.net/gh/simple-icons/simple-icons/icons/facebook.svg"
        },
        "LinkedIn": {
            "url": "https://www.linkedin.com/school/cornell-university-public-health/",
            "icon": "https://cdn.jsdelivr.net/gh/simple-icons/simple-icons/icons/linkedin.svg"
        },
        "Instagram": {
            "url": "https://www.instagram.com/cornellmph/#",
            "icon": "https://cdn.jsdelivr.net/gh/simple-icons/simple-icons/icons/instagram.svg"
        },
        "X": {
        "url": "https://x.com/cornellmph",
        "icon": "https://cdn.jsdelivr.net/gh/simple-icons/simple-icons/icons/x.svg"
        }
    }

    col1, col2, col3, col4 = st.columns(4)

    for col, (name, info) in zip([col1, col2, col3, col4], social_media.items()):
        with col:
            st.markdown(
                f"""
                <div style="
                    background-color: white;
                    border-radius: 12px;
                    padding: 20px;
                    text-align: center;
                    box-shadow: 0 2px 6px rgba(0,0,0,0.1);
                ">
                    <a href="{info['url']}" target="_blank" style="text-decoration: none; color: inherit;">
                        <img src="{info['icon']}" width="40" style="margin-bottom: 12px;">
                        <div style="font-size: 16px; font-weight:600;">{name}</div>
                    </a>
                </div>
                """,
                unsafe_allow_html=True
            )


    st.markdown("<div style='height:40px;'></div>", unsafe_allow_html=True)
    st.button("Start Over 🔄", on_click=reset) 

   