
import streamlit as st

# ==========================================
# SAKHI - GLOBAL SAFETY & SUPPORT NETWORK
# ==========================================

st.set_page_config(
    page_title="SAKHI | Global Support Network",
    page_icon="🌷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

if "navigation_page" not in st.session_state:
    st.session_state.navigation_page = "Home"


def navigate_to(page):
    st.session_state.navigation_page = page


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #FAF8FC;
}

[data-testid="stSidebar"] {
    background-color: #F0EAF7;
}

.main-title {
    font-size: 52px;
    font-weight: 800;
    color: #49345F;
    letter-spacing: 3px;
}

.tagline {
    font-size: 19px;
    color: #806B91;
    margin-bottom: 25px;
}

.section-title {
    color: #49345F;
    font-size: 27px;
    font-weight: 700;
}

.info-card {
    background-color: white;
    border: 1px solid #E8DDF0;
    border-radius: 16px;
    padding: 20px;
}

.stButton > button {
    border-radius: 10px;
    border: 1px solid #D9C9E8;
    color: #49345F;
    background-color: white;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #EDE3F5;
    border-color: #A88ABD;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown(
    "<h1 style='color:#49345F;'>🌷 SAKHI</h1>",
    unsafe_allow_html=True
)

st.sidebar.caption("GLOBAL SAFETY & SUPPORT NETWORK")

st.sidebar.divider()

pages = [
    "Home",
    "Emergency Help",
    "Know Your Rights",
    "Find Support",
    "About & Sources"
]

selected_page = st.sidebar.radio(
    "NAVIGATION",
    pages,
    key="navigation_page"
)

st.sidebar.divider()

st.sidebar.info(
    "A platform for reliable information, "
    "awareness and access to support."
)

st.sidebar.caption(
    "Designed for women and girls worldwide."
)


# ==========================================
# HOME PAGE
# ==========================================

if selected_page == "Home":

    st.markdown(
        '<div class="main-title">SAKHI 🌷</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="tagline">'
        'You deserve safety. You deserve support. '
        'You deserve to be heard.'
        '</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Welcome to SAKHI — a global platform "
        "connecting women and girls with reliable "
        "information, official support services "
        "and educational resources."
    )

    st.error(
        "Immediate danger? Do not wait for this website. "
        "Contact your local emergency service directly."
    )

    st.markdown(
        '<div class="section-title">'
        'How can we help you today?'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("🆘 Emergency Help")

            st.write(
                "Find emergency contacts and "
                "verified support services."
            )

            st.button(
                "Explore Emergency Help →",
                key="home_emergency",
                use_container_width=True,
                on_click=navigate_to,
                args=("Emergency Help",)
            )

        with st.container(border=True):

            st.subheader("⚖️ Know Your Rights")

            st.write(
                "Understand important legal protections "
                "in simple language."
            )

            st.button(
                "Explore Your Rights →",
                key="home_rights",
                use_container_width=True,
                on_click=navigate_to,
                args=("Know Your Rights",)
            )

    with col2:

        with st.container(border=True):

            st.subheader("🤝 Find Support")

            st.write(
                "Explore government services, "
                "organizations and support resources."
            )

            st.button(
                "Find Support →",
                key="home_support",
                use_container_width=True,
                on_click=navigate_to,
                args=("Find Support",)
            )

        with st.container(border=True):

            st.subheader("🌍 Global Access")

            st.write(
                "A platform being developed to "
                "support different countries and languages."
            )

            st.button(
                "About SAKHI →",
                key="home_about",
                use_container_width=True,
                on_click=navigate_to,
                args=("About & Sources",)
            )

    st.divider()

    st.markdown("### Our Mission")

    st.write(
        "We believe that reliable information, "
        "education and access to support should "
        "be available to every girl and woman, "
        "everywhere."
    )


# ==========================================
# EMERGENCY HELP
# ==========================================

elif selected_page == "Emergency Help":

    st.title("🆘 Emergency Help Centre")

    st.write(
        "Verified Indian support contacts. "
        "These numbers are specific to India."
    )

    st.error(
        "If someone is in immediate danger, "
        "contact emergency services directly."
    )

    helplines = [

        {
            "name": "Emergency Response",
            "number": "112",
            "description": "National emergency response service.",
            "source": "https://112.gov.in/"
        },

        {
            "name": "Women Helpline",
            "number": "181",
            "description": "Women in distress can seek assistance.",
            "source": "https://www.missionshakti.wcd.gov.in/"
        },

        {
            "name": "Child Helpline",
            "number": "1098",
            "description": "Support for children needing care and protection.",
            "source": "https://www.missionshakti.wcd.gov.in/"
        },

        {
            "name": "NALSA Legal Aid",
            "number": "15100",
            "description": "National legal aid assistance.",
            "source": "https://nalsa.gov.in/"
        },

        {
            "name": "Cyber Crime Helpline",
            "number": "1930",
            "description": "Cybercrime and online financial fraud reporting.",
            "source": "https://cybercrime.gov.in/"
        }

    ]

    for item in helplines:

        with st.container(border=True):

            st.subheader(item["name"])

            st.title(item["number"])

            st.write(item["description"])

            st.markdown(
                f"[Official Website]({item['source']})"
            )

            st.markdown(
                f"[Open Phone Dialer](tel:{item['number']})"
            )

    st.warning(
        "Women Helpline 181 availability may vary "
        "by state or union territory. Verify local "
        "availability. Use 112 for immediate emergencies."
    )

    st.caption(
        "Contact information must be checked regularly "
        "before being treated as currently operational."
    )


# ==========================================
# KNOW YOUR RIGHTS
# ==========================================

elif selected_page == "Know Your Rights":

    st.title("⚖️ Know Your Rights")

    st.write(
        "Understand important legal protections "
        "through reliable government information."
    )

    st.info(
        "This section currently provides a list of "
        "educational topics. Verified legal explanations "
        "will be added after researching official legislation."
    )

    rights_topics = [

        "Protection from domestic violence",

        "Right to education",

        "Protection from child marriage",

        "Protection from dowry-related offences",

        "Child protection and welfare",

        "Access to free legal aid"

    ]

    for topic in rights_topics:

        st.markdown(f"#### • {topic}")

    st.divider()

    st.markdown("### Official Legal Resources")

    st.markdown(
        "[National Legal Services Authority](https://nalsa.gov.in/)"
    )

    st.markdown(
        "[India Code — Government Legislation](https://www.indiacode.nic.in/)"
    )

    st.markdown(
        "[Ministry of Women and Child Development]"
        "(https://www.wcd.gov.in/)"
    )

    st.caption(
        "SAKHI provides educational information, "
        "not individual legal advice."
    )


# ==========================================
# FIND SUPPORT
# ==========================================

elif selected_page == "Find Support":

    st.title("🤝 Find Support")

    st.write(
        "Explore official Indian organizations "
        "and government support resources."
    )

    resources = [

        {
            "name": "Mission Shakti",
            "description": "Government initiative for women's safety and empowerment.",
            "url": "https://missionshakti.wcd.gov.in/"
        },

        {
            "name": "Ministry of Women and Child Development",
            "description": "Government programmes for women and children.",
            "url": "https://www.wcd.gov.in/"
        },

        {
            "name": "National Legal Services Authority",
            "description": "Legal aid and legal services information.",
            "url": "https://nalsa.gov.in/"
        },

        {
            "name": "National Cyber Crime Portal",
            "description": "Official cybercrime reporting portal.",
            "url": "https://cybercrime.gov.in/"
        }

    ]

    for resource in resources:

        with st.container(border=True):

            st.subheader(resource["name"])

            st.write(resource["description"])

            st.markdown(
                f"[Visit Official Website]({resource['url']})"
            )

    st.divider()

    st.info(
        "Our next development stage will introduce "
        "a searchable database of verified support "
        "organizations and One Stop Centres."
    )


# ==========================================
# ABOUT & SOURCES
# ==========================================

elif selected_page == "About & Sources":

    st.title("🌷 About SAKHI")

    st.write(
        "SAKHI is an independent social-impact project "
        "created to improve access to safety information, "
        "legal awareness and trusted support resources."
    )

    st.markdown("### Our Principles")

    principles = [

        "Verified information",

        "Respect for privacy",

        "Accessible language",

        "Country-specific resources",

        "Transparent information sources",

        "Responsible AI"

    ]

    for principle in principles:

        st.markdown(f"✓ {principle}")

    st.divider()

    st.markdown("### Official Indian Sources")

    sources = {

        "Ministry of Women and Child Development":
        "https://www.wcd.gov.in/",

        "Mission Shakti":
        "https://missionshakti.wcd.gov.in/",

        "National Legal Services Authority":
        "https://nalsa.gov.in/",

        "Emergency Response":
        "https://112.gov.in/",

        "National Cyber Crime Portal":
        "https://cybercrime.gov.in/",

        "India Code":
        "https://www.indiacode.nic.in/"

    }

    for name, url in sources.items():

        st.markdown(f"- [{name}]({url})")

    st.divider()

    st.caption(
        "SAKHI is an independent educational and "
        "information project. It is not a government "
        "website, emergency dispatch service or "
        "substitute for professional legal assistance."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#806B91;">
        🌷 <b>SAKHI</b><br>
        Every Girl Deserves Support.<br>
        <small>Global Safety & Support Network</small>
    </div>
    """,
    unsafe_allow_html=True
)

