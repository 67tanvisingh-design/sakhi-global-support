
import streamlit as st
from datetime import date

# =====================================================
# SAKHI | GLOBAL SAFETY & SUPPORT NETWORK
# =====================================================

st.set_page_config(
    page_title="SAKHI | Global Support Network",
    page_icon="🌷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# COUNTRY DATABASE
# Emergency numbers are general public reference data.
# Always confirm local availability with official sources.
# =====================================================

COUNTRIES = {
    "🇮🇳 India": {
        "name": "India",
        "number": "112",
        "description": "National emergency response",
        "source": "https://112.gov.in/",
        "region": "Asia"
    },
    "🇺🇸 United States": {
        "name": "United States",
        "number": "911",
        "description": "Police, fire and medical emergencies",
        "source": "https://www.911.gov/",
        "region": "Americas"
    },
    "🇬🇧 United Kingdom": {
        "name": "United Kingdom",
        "number": "999 / 112",
        "description": "Emergency services",
        "source": "https://www.gov.uk/when-you-can-call-999",
        "region": "Europe"
    },
    "🇨🇦 Canada": {
        "name": "Canada",
        "number": "911",
        "description": "Emergency services",
        "source": "https://www.canada.ca/",
        "region": "Americas"
    },
    "🇦🇺 Australia": {
        "name": "Australia",
        "number": "000",
        "description": "Police, fire and ambulance",
        "source": "https://www.triplezero.gov.au/",
        "region": "Oceania"
    },
    "🇳🇿 New Zealand": {
        "name": "New Zealand",
        "number": "111",
        "description": "Emergency services",
        "source": "https://www.police.govt.nz/",
        "region": "Oceania"
    },
    "🇩🇪 Germany": {
        "name": "Germany",
        "number": "112",
        "description": "Fire and ambulance; police 110",
        "source": "https://www.bbk.bund.de/",
        "region": "Europe"
    },
    "🇫🇷 France": {
        "name": "France",
        "number": "112",
        "description": "European emergency number",
        "source": "https://www.service-public.fr/",
        "region": "Europe"
    },
    "🇮🇹 Italy": {
        "name": "Italy",
        "number": "112",
        "description": "Emergency services",
        "source": "https://www.carabinieri.it/",
        "region": "Europe"
    },
    "🇪🇸 Spain": {
        "name": "Spain",
        "number": "112",
        "description": "Emergency services",
        "source": "https://www.112.es/",
        "region": "Europe"
    },
    "🇳🇱 Netherlands": {
        "name": "Netherlands",
        "number": "112",
        "description": "Emergency services",
        "source": "https://www.government.nl/",
        "region": "Europe"
    },
    "🇯🇵 Japan": {
        "name": "Japan",
        "number": "110 / 119",
        "description": "Police 110; fire and ambulance 119",
        "source": "https://www.npa.go.jp/english/",
        "region": "Asia"
    },
    "🇸🇬 Singapore": {
        "name": "Singapore",
        "number": "999 / 995",
        "description": "Police 999; ambulance and fire 995",
        "source": "https://www.scdf.gov.sg/",
        "region": "Asia"
    },
    "🇦🇪 United Arab Emirates": {
        "name": "United Arab Emirates",
        "number": "999 / 998 / 997",
        "description": "Police 999; ambulance 998; fire 997",
        "source": "https://u.ae/",
        "region": "Middle East"
    },
    "🇧🇷 Brazil": {
        "name": "Brazil",
        "number": "190 / 192 / 193",
        "description": "Police 190; ambulance 192; fire 193",
        "source": "https://www.gov.br/",
        "region": "Americas"
    },
    "🇿🇦 South Africa": {
        "name": "South Africa",
        "number": "10111 / 10177",
        "description": "Police 10111; ambulance 10177",
        "source": "https://www.gov.za/",
        "region": "Africa"
    },
    "🇲🇽 Mexico": {
        "name": "Mexico",
        "number": "911",
        "description": "Emergency services",
        "source": "https://www.gob.mx/",
        "region": "Americas"
    },
    "🇵🇭 Philippines": {
        "name": "Philippines",
        "number": "911",
        "description": "Emergency services",
        "source": "https://www.gov.ph/",
        "region": "Asia"
    },
    "🇹🇭 Thailand": {
        "name": "Thailand",
        "number": "191 / 1669",
        "description": "Police 191; medical emergency 1669",
        "source": "https://www.thailand.go.th/",
        "region": "Asia"
    },
    "🇳🇬 Nigeria": {
        "name": "Nigeria",
        "number": "112",
        "description": "Emergency response",
        "source": "https://nema.gov.ng/",
        "region": "Africa"
    }
}

# =====================================================
# INDIA SPECIALIST HELPLINES
# =====================================================

INDIA_HELPLINES = [
    {
        "name": "Emergency Response",
        "number": "112",
        "description": "National emergency response service.",
        "url": "https://112.gov.in/",
        "category": "Emergency"
    },
    {
        "name": "Women Helpline",
        "number": "181",
        "description": "Women seeking assistance and support.",
        "url": "https://missionshakti.wcd.gov.in/",
        "category": "Women"
    },
    {
        "name": "Child Helpline",
        "number": "1098",
        "description": "Children needing care and protection.",
        "url": "https://www.missionshakti.wcd.gov.in/",
        "category": "Children"
    },
    {
        "name": "Legal Aid",
        "number": "15100",
        "description": "National Legal Services Authority assistance.",
        "url": "https://nalsa.gov.in/",
        "category": "Legal"
    },
    {
        "name": "Cyber Crime Helpline",
        "number": "1930",
        "description": "Online financial cybercrime reporting.",
        "url": "https://cybercrime.gov.in/",
        "category": "Cyber Safety"
    }
]

# =====================================================
# INTERNATIONAL SUPPORT DIRECTORIES
# =====================================================

GLOBAL_RESOURCES = [
    {
        "name": "Find A Helpline",
        "category": "Mental Health & Crisis Support",
        "description": (
            "Search for free and confidential support "
            "services by country and topic."
        ),
        "url": "https://findahelpline.com/"
    },
    {
        "name": "Child Helpline International",
        "category": "Children's Support",
        "description": (
            "Find child helplines in countries and territories "
            "around the world."
        ),
        "url": (
            "https://childhelplineinternational.org/"
            "child-network-landing-page/find-a-child-helpline/"
        )
    },
    {
        "name": "UN Women",
        "category": "Women's Rights",
        "description": (
            "International information, resources and "
            "programmes supporting women's rights."
        ),
        "url": "https://www.unwomen.org/"
    },
    {
        "name": "UNICEF",
        "category": "Child Protection",
        "description": (
            "Global child protection, education and "
            "welfare resources."
        ),
        "url": "https://www.unicef.org/"
    },
    {
        "name": "WHO",
        "category": "Health Information",
        "description": (
            "International health information and "
            "public health resources."
        ),
        "url": "https://www.who.int/"
    },
    {
        "name": "INHOPE",
        "category": "Online Child Safety",
        "description": (
            "International network supporting the reporting "
            "of child sexual abuse material online."
        ),
        "url": "https://inhope.org/"
    }
]

# =====================================================
# INDIA SUPPORT ORGANISATIONS
# =====================================================

INDIA_RESOURCES = [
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
        "description": "Official online cybercrime reporting.",
        "url": "https://cybercrime.gov.in/"
    },
    {
        "name": "India Code",
        "description": "Official central legislation database.",
        "url": "https://www.indiacode.nic.in/"
    },
    {
        "name": "National Commission for Women",
        "description": "Information about women's rights and complaints.",
        "url": "https://www.ncw.gov.in/"
    }
]

# =====================================================
# RIGHTS EDUCATION
# =====================================================

RIGHTS_TOPICS = [
    {
        "title": "Protection from Domestic Violence",
        "description": (
            "Learn about legal protections and support "
            "available under the Protection of Women "
            "from Domestic Violence Act, 2005."
        )
    },
    {
        "title": "Right to Education",
        "description": (
            "Understand educational rights and "
            "the Right of Children to Free and "
            "Compulsory Education Act, 2009."
        )
    },
    {
        "title": "Protection from Child Marriage",
        "description": (
            "Learn about the Prohibition of Child Marriage Act, 2006."
        )
    },
    {
        "title": "Protection from Dowry-Related Offences",
        "description": (
            "Understand the Dowry Prohibition Act, 1961 "
            "and related legal protections."
        )
    },
    {
        "title": "Child Protection",
        "description": (
            "Explore the Juvenile Justice Act and "
            "Protection of Children from Sexual Offences Act."
        )
    },
    {
        "title": "Free Legal Aid",
        "description": (
            "Learn how eligible individuals can access "
            "legal services through NALSA."
        )
    }
]

# =====================================================
# SESSION STATE
# =====================================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "country" not in st.session_state:
    st.session_state.country = "🇮🇳 India"

if "search_query" not in st.session_state:
    st.session_state.search_query = ""


def go_to(page):
    st.session_state.page = page


# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background: #F7F8FC;
    color: #20243A;
}

[data-testid="stSidebar"] {
    background: #ECEBFA;
}

.main-title {
    font-size: 54px;
    font-weight: 850;
    color: #403D78;
    letter-spacing: 3px;
}

.tagline {
    font-size: 18px;
    color: #77749B;
    margin-bottom: 20px;
}

.section-title {
    font-size: 27px;
    font-weight: 750;
    color: #403D78;
}

.small-muted {
    color: #77749B;
    font-size: 13px;
}

.stButton > button {
    border-radius: 11px;
    border: 1px solid #D7D5EF;
    background: white;
    color: #403D78;
    font-weight: 650;
    min-height: 42px;
}

.stButton > button:hover {
    background: #EAE9FA;
    border-color: #9995CC;
    color: #403D78;
}

a {
    color: #635EB0 !important;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border-radius: 14px;
    border: 1px solid #E5E4F1;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown(
    "<h1 style='color:#403D78;'>🌷 SAKHI</h1>",
    unsafe_allow_html=True
)

st.sidebar.caption("GLOBAL SAFETY & SUPPORT NETWORK")

st.sidebar.divider()

st.sidebar.markdown("### 🌍 Select your country")

selected_country = st.sidebar.selectbox(
    "Country / Region",
    list(COUNTRIES.keys()),
    key="country"
)

country_data = COUNTRIES[selected_country]

st.sidebar.success(
    f"Selected: {country_data['name']}"
)

st.sidebar.divider()

pages = [
    "Home",
    "Emergency Help",
    "Find Support",
    "Know Your Rights",
    "Safety Centre",
    "Resource Library",
    "About & Sources"
]

selected_page = st.sidebar.radio(
    "NAVIGATION",
    pages,
    key="page"
)

st.sidebar.divider()

st.sidebar.markdown("### Our commitment")

st.sidebar.caption(
    "Reliable information. Respect. Privacy. "
    "Access to support."
)

st.sidebar.caption(
    "Independent educational project."
)


# =====================================================
# REUSABLE RESOURCE CARD
# =====================================================

def resource_card(name, description, url, category=None):

    with st.container(border=True):

        st.markdown(f"#### {name}")

        if category:
            st.caption(category)

        st.write(description)

        st.markdown(
            f"[Visit official / directory website]({url})"
        )


# =====================================================
# HOME
# =====================================================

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
        "SAKHI is an international information platform "
        "designed to help women and girls discover "
        "reliable safety information, emergency contacts "
        "and support resources."
    )

    st.error(
        "IN AN IMMEDIATE EMERGENCY: Contact your local "
        "emergency service directly. Do not wait for "
        "a response from this website."
    )

    st.markdown(
        '<div class="section-title">Your Support Dashboard</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Countries / Regions", len(COUNTRIES))

    with col2:
        st.metric("International Resources", len(GLOBAL_RESOURCES))

    with col3:
        st.metric("India Support Contacts", len(INDIA_HELPLINES))

    st.divider()

    st.markdown("### How can we help you?")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("🆘 Emergency Help")

            st.write(
                "Find emergency contacts for your selected country."
            )

            st.button(
                "Open Emergency Centre →",
                key="home_emergency",
                use_container_width=True,
                on_click=go_to,
                args=("Emergency Help",)
            )

        with st.container(border=True):

            st.subheader("⚖️ Know Your Rights")

            st.write(
                "Explore legal awareness and official legislation."
            )

            st.button(
                "Explore Rights →",
                key="home_rights",
                use_container_width=True,
                on_click=go_to,
                args=("Know Your Rights",)
            )

    with col2:

        with st.container(border=True):

            st.subheader("🤝 Find Support")

            st.write(
                "Discover international and country-specific "
                "support organisations."
            )

            st.button(
                "Find Support →",
                key="home_support",
                use_container_width=True,
                on_click=go_to,
                args=("Find Support",)
            )

        with st.container(border=True):

            st.subheader("🛡️ Safety Centre")

            st.write(
                "Explore digital safety, privacy and "
                "general safety education."
            )

            st.button(
                "Open Safety Centre →",
                key="home_safety",
                use_container_width=True,
                on_click=go_to,
                args=("Safety Centre",)
            )

    st.divider()

    st.markdown("### 🌍 Global Support")

    st.write(
        "Selected country: ",
        country_data["name"]
    )

    st.markdown(
        f"**Emergency reference:** {country_data['number']}"
    )

    st.markdown(
        f"[Country emergency information]({country_data['source']})"
    )

    st.divider()

    st.markdown("### Our Mission")

    st.write(
        "Our mission is to make reliable information, "
        "legal awareness and access to trusted support "
        "easier to discover, regardless of where someone lives."
    )


# =====================================================
# EMERGENCY HELP
# =====================================================

elif selected_page == "Emergency Help":

    st.title("🆘 Emergency Help Centre")

    st.write(
        f"Emergency information for {country_data['name']}."
    )

    st.error(
        "If someone is in immediate danger, contact "
        "local emergency services directly."
    )

    st.markdown("### Primary emergency reference")

    with st.container(border=True):

        st.subheader(country_data["name"])

        st.title(country_data["number"])

        st.write(country_data["description"])

        # A single dial link is offered only when there
        # is one general emergency number.

        if "/" not in country_data["number"]:
            st.markdown(
                f"[Open Phone Dialer](tel:{country_data['number']})"
            )
        else:
            st.info(
                "Multiple service-specific numbers are listed. "
                "Choose the appropriate number using the official "
                "country source below."
            )

        st.markdown(
            f"[Official country information]({country_data['source']})"
        )

    st.caption(
        "Emergency reference data is not a live dispatch service. "
        "Numbers, access and coverage may change."
    )

    st.divider()

    st.markdown("### 🇮🇳 Additional Indian Helplines")

    if country_data["name"] == "India":

        st.write(
            "These specialist contacts are included in the "
            "India directory. Check their current availability "
            "and eligibility through the linked official sources."
        )

        for item in INDIA_HELPLINES:

            with st.container(border=True):

                st.subheader(item["name"])

                st.title(item["number"])

                st.write(item["description"])

                st.caption(item["category"])

                st.markdown(
                    f"[Official information]({item['url']})"
                )

                st.markdown(
                    f"[Open Phone Dialer](tel:{item['number']})"
                )

    else:

        st.info(
            "Indian specialist contacts are shown only "
            "when India is selected."
        )

    st.divider()

    st.markdown("### 🌍 International support directories")

    st.write(
        "For specialist women's, children's and crisis "
        "support, use these international directories. "
        "They allow you to search by country and service."
    )

    for resource in GLOBAL_RESOURCES:

        if resource["category"] in [
            "Mental Health & Crisis Support",
            "Women's Rights",
            "Children's Support"
        ]:

            resource_card(
                resource["name"],
                resource["description"],
                resource["url"],
                resource["category"]
            )


# =====================================================
# FIND SUPPORT
# =====================================================

elif selected_page == "Find Support":

    st.title("🤝 Find Support")

    st.write(
        "Discover organisations, helplines and "
        "government support resources."
    )

    search = st.text_input(
        "🔍 Search support resources",
        placeholder="Search women, children, legal aid, health..."
    )

    category = st.selectbox(
        "Filter by category",
        [
            "All",
            "Women's Rights",
            "Children's Support",
            "Mental Health & Crisis Support",
            "Child Protection",
            "Health Information",
            "Online Child Safety"
        ]
    )

    international_matches = []

    for resource in GLOBAL_RESOURCES:

        matches_search = (
            search.lower() in (
                resource["name"] + " " +
                resource["description"] + " " +
                resource["category"]
            ).lower()
        )

        matches_category = (
            category == "All" or
            resource["category"] == category
        )

        if matches_search and matches_category:
            international_matches.append(resource)

    st.markdown("### 🌍 International resources")

    if international_matches:

        for resource in international_matches:

            resource_card(
                resource["name"],
                resource["description"],
                resource["url"],
                resource["category"]
            )

    else:

        st.info("No matching international resources found.")

    if country_data["name"] == "India":

        st.divider()

        st.markdown("### 🇮🇳 Indian organisations")

        india_matches = []

        for resource in INDIA_RESOURCES:

            if search.lower() in (
                resource["name"] + " " +
                resource["description"]
            ).lower():

                india_matches.append(resource)

        for resource in india_matches:

            resource_card(
                resource["name"],
                resource["description"],
                resource["url"]
            )

    st.divider()

    st.markdown("### 📍 Find support in your country")

    st.write(
        "Search the international directories below "
        "for country-specific services."
    )

    st.link_button(
        "Search Find A Helpline",
        "https://findahelpline.com/",
        use_container_width=True
    )

    st.link_button(
        "Find a Child Helpline",
        "https://childhelplineinternational.org/"
        "child-network-landing-page/find-a-child-helpline/",
        use_container_width=True
    )


# =====================================================
# KNOW YOUR RIGHTS
# =====================================================

elif selected_page == "Know Your Rights":

    st.title("⚖️ Know Your Rights")

    st.write(
        "Legal awareness helps people understand "
        "their rights and where to find reliable assistance."
    )

    if country_data["name"] == "India":

        st.success("India legal awareness directory")

        st.info(
            "The following are educational summaries. "
            "They are not individual legal advice."
        )

        for topic in RIGHTS_TOPICS:

            with st.container(border=True):

                st.subheader(topic["title"])

                st.write(topic["description"])

        st.divider()

        st.markdown("### Official Indian legal sources")

        resource_card(
            "India Code",
            "Official database of Indian central legislation.",
            "https://www.indiacode.nic.in/"
        )

        resource_card(
            "National Legal Services Authority",
            "Information about legal aid and legal services.",
            "https://nalsa.gov.in/"
        )

        resource_card(
            "National Commission for Women",
            "Information about women's rights and complaints.",
            "https://www.ncw.gov.in/"
        )

        resource_card(
            "Ministry of Women and Child Development",
            "Government information and programmes.",
            "https://www.wcd.gov.in/"
        )

    else:

        st.info(
            f"Country-specific legal information for "
            f"{country_data['name']} is not yet published "
            "in the SAKHI directory."
        )

        st.write(
            "Please consult the relevant government "
            "legal information website or a qualified "
            "legal professional in your country."
        )

        st.markdown(
            f"[Visit country government portal]({country_data['source']})"
        )

        st.markdown(
            "[Explore UN Women resources](https://www.unwomen.org/)"
        )


# =====================================================
# SAFETY CENTRE
# =====================================================

elif selected_page == "Safety Centre":

    st.title("🛡️ Personal & Digital Safety Centre")

    st.write(
        "Educational information about privacy, "
        "online safety and finding trusted assistance."
    )

    st.warning(
        "If you are in immediate danger, contact "
        "emergency services or a trusted local support "
        "organisation. This page is not an emergency service."
    )

    with st.expander("🔐 Digital Privacy"):

        st.markdown("""
        - Be careful about sharing personal information online.
        - Use strong, unique passwords.
        - Enable two-factor authentication where possible.
        - Review app permissions and account privacy settings.
        - Avoid sharing private documents with unknown people.
        - Be cautious about suspicious links and messages.
        """)

    with st.expander("📱 Online Harassment"):

        st.markdown("""
        - You deserve respectful treatment online.
        - Use the reporting tools provided by platforms.
        - Keep relevant evidence when it is safe to do so.
        - Seek assistance from a trusted person or appropriate
          official reporting organisation.
        - Do not engage with threatening or suspicious accounts.
        """)

    with st.expander("🤝 Finding Trusted Assistance"):

        st.markdown("""
        - Look for established government organisations.
        - Check the organisation's official website.
        - Confirm the contact details before relying on them.
        - Be careful of people demanding money for emergency help.
        - Ask a trusted adult or qualified professional for help
          when appropriate.
        """)

    with st.expander("📚 Understanding Your Rights"):

        st.markdown("""
        - Laws vary between countries.
        - Read official legislation and government information.
        - Seek qualified legal assistance for individual cases.
        - Do not rely on unverified social media legal advice.
        """)

    st.divider()

    st.markdown("### International safety resources")

    resource_card(
        "UN Women",
        "Global information about women's rights and equality.",
        "https://www.unwomen.org/"
    )

    resource_card(
        "UNICEF",
        "Child protection and child welfare resources.",
        "https://www.unicef.org/"
    )


# =====================================================
# RESOURCE LIBRARY
# =====================================================

elif selected_page == "Resource Library":

    st.title("📚 SAKHI Resource Library")

    st.write(
        "A collection of educational and official "
        "information resources."
    )

    resources = GLOBAL_RESOURCES.copy()

    if country_data["name"] == "India":

        resources.extend([
            {
                "name": "India Code",
                "category": "Indian Legislation",
                "description": "Official Indian legislation database.",
                "url": "https://www.indiacode.nic.in/"
            },
            {
                "name": "Mission Shakti",
                "category": "Indian Government",
                "description": "Women's safety and empowerment initiative.",
                "url": "https://missionshakti.wcd.gov.in/"
            },
            {
                "name": "National Legal Services Authority",
                "category": "Indian Legal Aid",
                "description": "Legal services and legal aid.",
                "url": "https://nalsa.gov.in/"
            }
        ])

    search = st.text_input(
        "🔍 Search the library",
        placeholder="Search for a resource..."
    )

    for resource in resources:

        if search.lower() in (
            resource["name"] + " " +
            resource["category"] + " " +
            resource["description"]
        ).lower():

            resource_card(
                resource["name"],
                resource["description"],
                resource["url"],
                resource["category"]
            )


# =====================================================
# ABOUT & SOURCES
# =====================================================

elif selected_page == "About & Sources":

    st.title("🌷 About SAKHI")

    st.markdown(
        "### Global Safety & Support Network"
    )

    st.write(
        "SAKHI is an independent social-impact and "
        "educational project designed to improve access "
        "to safety information, legal awareness and "
        "support resources for women and girls."
    )

    st.divider()

    st.markdown("### Our Vision")

    st.write(
        "A world where every woman and girl can more "
        "easily discover reliable information and "
        "appropriate support."
    )

    st.markdown("### Our Principles")

    principles = [
        "Reliable information",
        "Respect for privacy",
        "Accessible language",
        "Country-specific resources",
        "Transparent sources",
        "Responsible technology",
        "Inclusive access"
    ]

    for principle in principles:

        st.markdown(f"✓ {principle}")

    st.divider()

    st.markdown("### International Sources")

    for resource in GLOBAL_RESOURCES:

        resource_card(
            resource["name"],
            resource["description"],
            resource["url"],
            resource["category"]
        )

    st.divider()

    st.markdown("### Emergency Number Reference")

    st.markdown(
        "[Microsoft country and region emergency-number reference]"
        "(https://learn.microsoft.com/en-us/microsoftteams/"
        "emergency-numbers-reference)"
    )

    st.markdown(
        "[US Department of State — Emergency numbers abroad]"
        "(https://travel.state.gov/content/dam/students-abroad/"
        "pdfs/911_ABROAD.pdf)"
    )

    st.markdown(
        "[India Emergency Response Support System]"
        "(https://112.gov.in/)"
    )

    st.divider()

    st.markdown("### Data & Verification Policy")

    st.write(
        "SAKHI links to established organisations and "
        "public reference sources. Contact information "
        "can change, and directory inclusion does not "
        "guarantee that a service is operational, free, "
        "confidential or available in every region."
    )

    st.write(
        "Before relying on a contact, users should check "
        "its official source and local availability."
    )

    st.write(
        f"Application information page date: {date.today().strftime('%d %B %Y')}"
    )

    st.divider()

    st.markdown("### Important Disclaimer")

    st.caption(
        "SAKHI is an independent educational project. "
        "It is not a government website, emergency "
        "dispatch service, legal practice, medical "
        "provider or crisis counselling service. "
        "It does not guarantee the availability of "
        "external organisations."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        color:#77749B;
    ">
        <h2 style="color:#403D78;">🌷 SAKHI</h2>

        <b>Every Girl Deserves Support.</b>

        <p>Global Safety & Support Network</p>

        <small>
        Independent Social Impact Project
        </small>
    </div>
    """,
    unsafe_allow_html=True
)
