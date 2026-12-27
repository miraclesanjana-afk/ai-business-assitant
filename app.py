
import streamlit as st
import uuid
from datetime import datetime

from ai_engine import ask_ai


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="GrowthPilot | AI Business Workspace",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. SESSION STATE
# =========================================================

if "chats" not in st.session_state:
    first_id = str(uuid.uuid4())

    st.session_state.chats = {
        first_id: {
            "title": "New Conversation",
            "messages": [],
            "created": datetime.now().strftime("%d %b %Y")
        }
    }

    st.session_state.active_chat = first_id

if "active_page" not in st.session_state:
    st.session_state.active_page = "Dashboard"

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def current_chat():
    chat_id = st.session_state.active_chat

    if chat_id not in st.session_state.chats:
        chat_id = next(iter(st.session_state.chats))
        st.session_state.active_chat = chat_id

    return st.session_state.chats[chat_id]


def create_new_chat():
    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Conversation",
        "messages": [],
        "created": datetime.now().strftime("%d %b %Y")
    }

    st.session_state.active_chat = chat_id
    st.session_state.active_page = "AI Chat"
    st.session_state.pending_prompt = None


def send_question(question):
    chat = current_chat()

    question = question.strip()

    if not question:
        return

    chat["messages"].append({
        "role": "user",
        "content": question
    })

    if chat["title"] == "New Conversation":
        chat["title"] = question[:38] + (
            "..." if len(question) > 38 else ""
        )

    try:
        answer = ask_ai(chat["messages"])

        chat["messages"].append({
            "role": "assistant",
            "content": answer or "Please try again."
        })

    except Exception as error:
        chat["messages"].pop()

        st.error("Unable to generate a response.")
        st.caption(f"Technical details: {error}")


def total_messages():
    return sum(
        len(chat["messages"])
        for chat in st.session_state.chats.values()
    )


def total_responses():
    return sum(
        sum(
            1 for message in chat["messages"]
            if message["role"] == "assistant"
        )
        for chat in st.session_state.chats.values()
    )


# =========================================================
# 4. DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #0B111B;
    --sidebar: #101925;
    --surface: #151F2D;
    --surface-light: #1B2939;
    --border: #29394B;
    --green: #35C98A;
    --text: #F1F5F9;
    --muted: #91A0B4;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1550px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

.brand {
    font-size: 26px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand span {
    color: var(--green);
}

.brand-caption {
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 1.5px;
    margin-top: 5px;
}

.nav-heading {
    color: #8292A7;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* Buttons */

.stButton > button {
    width: 100%;
    min-height: 42px;
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 9px;
    font-weight: 500;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #263748;
    border-color: var(--green);
    color: white;
}

.stButton > button[kind="primary"] {
    background: var(--green);
    color: #071710;
    border: none;
    font-weight: 700;
}

/* Headings */

h1, h2, h3, h4 {
    color: var(--text) !important;
    letter-spacing: -0.6px;
}

/* Metric cards */

.gp-card {
    background: linear-gradient(145deg, #192637, #131E2B);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 19px;
    min-height: 115px;
}

.gp-label {
    color: #9BAABD;
    font-size: 12px;
}

.gp-value {
    color: white;
    font-size: 28px;
    font-weight: 800;
    margin-top: 10px;
}

.gp-note {
    color: #91A0B4;
    font-size: 11px;
    margin-top: 5px;
}

/* Hero */

.gp-hero {
    background:
        radial-gradient(circle at 90% 10%, #17513D 0%, transparent 35%),
        linear-gradient(120deg, #172839, #122B2B);
    border: 1px solid #28634E;
    border-radius: 16px;
    padding: 27px;
    margin-bottom: 20px;
}

.gp-hero-label {
    color: #75E7B4;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.3px;
}

.gp-hero-title {
    color: white;
    font-size: 28px;
    font-weight: 800;
    margin-top: 12px;
}

.gp-hero-description {
    color: #B2C8C1;
    font-size: 13px;
    margin-top: 8px;
}

/* Tool cards */

.gp-tool {
    background: #151F2D;
    border: 1px solid #29394B;
    border-radius: 13px;
    padding: 17px;
    min-height: 125px;
    margin-bottom: 10px;
}

.gp-tool-icon {
    font-size: 24px;
    margin-bottom: 9px;
}

.gp-tool-title {
    color: #F1F5F9;
    font-size: 14px;
    font-weight: 700;
}

.gp-tool-description {
    color: #93A2B5;
    font-size: 11px;
    line-height: 1.6;
    margin-top: 6px;
}

/* Chat */

div[data-testid="stChatMessage"] {
    background: #151F2D;
    border: 1px solid #29394B;
    border-radius: 13px;
    padding: 14px;
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    background: #172536;
    border: 1px solid #3D8066;
    border-radius: 13px;
}

div[data-testid="stChatInput"] textarea {
    color: white;
}

/* Context panels */

.gp-panel {
    background: #151F2D;
    border: 1px solid #29394B;
    border-radius: 12px;
    padding: 14px;
    margin-bottom: 12px;
}

.gp-muted {
    color: #91A0B4;
    font-size: 11px;
}

/* Footer */

.gp-footer {
    text-align: center;
    color: #718197;
    font-size: 10px;
    padding: 25px;
}

hr {
    border-color: var(--border);
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 5. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">↗ Growth<span>Pilot</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">AI BUSINESS WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="nav-heading">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    navigation = [
        ("Dashboard", "▦"),
        ("AI Chat", "◉"),
        ("AI Tools", "✧"),
        ("Content Studio", "✎"),
        ("Projects", "▤"),
        ("Analytics", "▥"),
        ("Settings", "⚙")
    ]

    for page, icon in navigation:

        active = st.session_state.active_page == page

        if st.button(
            f"{icon}   {page}",
            key=f"nav_{page}",
            use_container_width=True,
            type="primary" if active else "secondary"
        ):
            st.session_state.active_page = page
            st.rerun()

    st.divider()

    st.markdown(
        '<div class="nav-heading">RECENT CONVERSATIONS</div>',
        unsafe_allow_html=True
    )

    recent_chats = list(st.session_state.chats.items())[::-1][:7]

    for chat_id, chat in recent_chats:

        if st.button(
            f"◉  {chat['title'][:24]}",
            key=f"history_{chat_id}",
            use_container_width=True
        ):
            st.session_state.active_chat = chat_id
            st.session_state.active_page = "AI Chat"
            st.rerun()

    st.divider()

    st.markdown(
        '<div class="nav-heading">WORKSPACE PLAN</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="gp-card">
        <div style="font-weight:700;color:white;">
            ♛ GrowthPilot
        </div>
        <div style="font-size:11px;color:#9BAABD;margin-top:8px;">
            AI Business Workspace
        </div>
        <div style="font-size:10px;color:#91A0B4;margin-top:12px;">
            Usage tracking will be connected later.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 6. DASHBOARD
# =========================================================

def dashboard_page():

    st.markdown("### Business Command Centre")

    st.caption("Plan, create and grow your business with AI.")

    st.write("")

    conversations = len(st.session_state.chats)
    messages = total_messages()
    responses = total_responses()

    k1, k2, k3, k4 = st.columns(4)

    metrics = [
        (k1, "Projects / Chats", conversations, "Your conversations"),
        (k2, "AI Tasks", responses, "AI responses generated"),
        (k3, "Messages", messages, "Total messages"),
        (k4, "Saved Outputs", responses, "Responses in this session")
    ]

    for col, label, value, note in metrics:

        with col:
            st.markdown(
                f"""
                <div class="gp-card">
                    <div class="gp-label">{label}</div>
                    <div class="gp-value">{value}</div>
                    <div class="gp-note">{note}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")

    st.markdown("""
    <div class="gp-hero">
        <div class="gp-hero-label">✦ YOUR AI BUSINESS PARTNER</div>
        <div class="gp-hero-title">Ask GrowthPilot anything.</div>
        <div class="gp-hero-description">
            Generate strategies, create content, plan campaigns
            and discover new business opportunities.
        </div>
    </div>
    """, unsafe_allow_html=True)

    prompt = st.text_input(
        "Your request",
        placeholder="Describe what you want to create...",
        label_visibility="collapsed",
        key="dashboard_prompt"
    )

    if st.button("Start with AI →", type="primary"):

        if prompt.strip():
            create_new_chat()
            st.session_state.pending_prompt = prompt
            st.rerun()
        else:
            st.warning("Please enter your request.")

    st.write("")

    st.markdown("### Your Business Tools")

    tools = [
        ("🎯", "Marketing Strategy", "Build marketing plans and campaigns."),
        ("▤", "Social Content", "Create posts, captions and calendars."),
        ("✎", "Sales Copy", "Write ads, emails and landing pages."),
        ("▥", "Business Analysis", "Analyze performance and opportunities.")
    ]

    columns = st.columns(4)

    for i, (icon, title, description) in enumerate(tools):

        with columns[i]:

            st.markdown(
                f"""
                <div class="gp-tool">
                    <div class="gp-tool-icon">{icon}</div>
                    <div class="gp-tool-title">{title}</div>
                    <div class="gp-tool-description">{description}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button("Open tool →", key=f"dash_tool_{i}"):

                create_new_chat()

                st.session_state.pending_prompt = (
                    f"Help me with {title}. {description}"
                )

                st.rerun()

    st.write("")

    st.markdown("### Recent Activity")

    for chat_id, chat in list(st.session_state.chats.items())[::-1][:5]:

        with st.container(border=True):

            st.markdown(f"**{chat['title']}**")

            st.caption(
                f"{chat['created']} · {len(chat['messages'])} messages"
            )

            if st.button("Open conversation →", key=f"open_dash_{chat_id}"):

                st.session_state.active_chat = chat_id
                st.session_state.active_page = "AI Chat"
                st.rerun()


# =========================================================
# 7. AI CHAT
# =========================================================

def chat_page():

    chat = current_chat()

    st.markdown("### AI Chat Workspace")

    st.caption("Your intelligent partner for business growth.")

    history_col, conversation_col, context_col = st.columns(
        [1, 2.8, 1],
        gap="medium"
    )

    # LEFT: HISTORY

    with history_col:

        st.markdown("#### History")

        if st.button(
            "＋ New Chat",
            type="primary",
            use_container_width=True
        ):
            create_new_chat()
            st.rerun()

        st.caption("Recent conversations")

        for chat_id, item in list(st.session_state.chats.items())[::-1][:10]:

            if st.button(
                item["title"][:22],
                key=f"select_chat_{chat_id}",
                use_container_width=True
            ):
                st.session_state.active_chat = chat_id
                st.rerun()

    # CENTRE: CHAT

    with conversation_col:

        st.markdown("#### Conversation")

        st.caption(chat["title"])

        if not chat["messages"]:

            st.markdown("""
            <div class="gp-hero" style="text-align:center;padding:28px 15px;">
                <div style="font-size:30px;">✦</div>
                <div class="gp-hero-title">
                    How can I help you today?
                </div>
                <div class="gp-hero-description">
                    Ask about marketing, sales, content or business strategy.
                </div>
            </div>
            """, unsafe_allow_html=True)

            suggestions = [
                "Create a business growth strategy",
                "Generate Instagram content ideas",
                "Write a high-converting sales page",
                "Analyze business opportunities"
            ]

            for i, suggestion in enumerate(suggestions):

                if st.button(
                    suggestion,
                    key=f"suggestion_{i}",
                    use_container_width=True
                ):
                    st.session_state.pending_prompt = suggestion
                    st.rerun()

        # IMPORTANT: NO CUSTOM AVATAR FILE REFERENCES

        for message in chat["messages"]:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input("Ask GrowthPilot anything...")

        if st.session_state.pending_prompt:

            question = st.session_state.pending_prompt
            st.session_state.pending_prompt = None

        if question:

            with st.spinner("GrowthPilot is thinking..."):
                send_question(question)

            st.rerun()

    # RIGHT: CONTEXT

    with context_col:

        st.markdown("#### AI Context")

        st.markdown("""
        <div class="gp-tool">
            <div class="gp-tool-title">✦ AI Assistant</div>
            <div class="gp-tool-description">
                Connected to your configured OpenAI model.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Prompt tips**")

        tips = [
            "Be clear and specific.",
            "Share business context.",
            "Mention your audience.",
            "Specify the output format."
        ]

        for tip in tips:

            st.markdown(
                f"""
                <div style="
                    color:#A9B6C7;
                    font-size:11px;
                    padding:8px 0;
                    border-bottom:1px solid #29394B;
                ">
                    ✓ &nbsp; {tip}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        st.markdown("**Conversation details**")

        st.caption(f"Messages: {len(chat['messages'])}")
        st.caption(f"Created: {chat['created']}")

        if st.button("Clear conversation", use_container_width=True):

            chat["messages"] = []
            chat["title"] = "New Conversation"
            st.rerun()


# =========================================================
# 8. AI TOOLS
# =========================================================

def ai_tools_page():

    st.markdown("### AI Tools")

    st.caption("Your collection of AI-powered business tools.")

    tools = [
        ("🎯", "Marketing Strategy", "Build marketing strategies."),
        ("📱", "Social Media Content", "Generate posts and captions."),
        ("✍️", "Sales Copywriter", "Create sales copy and emails."),
        ("💡", "Business Ideas", "Discover business opportunities."),
        ("📊", "Business Analysis", "Analyze business performance."),
        ("🔍", "Market Research", "Research your target market."),
        ("📝", "Blog Writer", "Generate long-form content."),
        ("📈", "Growth Planner", "Create business growth plans.")
    ]

    columns = st.columns(4)

    for i, (icon, name, description) in enumerate(tools):

        with columns[i % 4]:

            st.markdown(
                f"""
                <div class="gp-tool">
                    <div class="gp-tool-icon">{icon}</div>
                    <div class="gp-tool-title">{name}</div>
                    <div class="gp-tool-description">{description}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button("Use tool →", key=f"tool_{i}"):

                create_new_chat()

                st.session_state.pending_prompt = (
                    f"Help me with {name}. {description}"
                )

                st.rerun()


# =========================================================
# 9. CONTENT STUDIO
# =========================================================

def content_studio_page():

    st.markdown("### Content Studio")

    st.caption("Create professional marketing content with AI.")

    content_type = st.selectbox(
        "Content type",
        [
            "Instagram Caption",
            "Instagram Reel Script",
            "LinkedIn Post",
            "YouTube Description",
            "Blog Article",
            "Marketing Email",
            "Advertisement Copy"
        ]
    )

    topic = st.text_area(
        "Content topic",
        placeholder="Describe your product, service or topic..."
    )

    audience = st.text_input(
        "Target audience",
        placeholder="e.g. Small business owners"
    )

    tone = st.selectbox(
        "Writing tone",
        ["Professional", "Friendly", "Persuasive", "Educational", "Creative"]
    )

    if st.button("Generate Content", type="primary"):

        if topic.strip():

            prompt = (
                f"Create {content_type} about {topic}. "
                f"Target audience: {audience or 'General audience'}. "
                f"Tone: {tone}. Make it engaging and ready to use."
            )

            create_new_chat()

            st.session_state.pending_prompt = prompt

            st.rerun()

        else:
            st.warning("Please enter a topic first.")


# =========================================================
# 10. PROJECTS
# =========================================================

def projects_page():

    st.markdown("### Projects")

    st.caption("Manage your conversations and ongoing work.")

    for chat_id, chat in list(st.session_state.chats.items())[::-1]:

        with st.container(border=True):

            st.markdown(f"**{chat['title']}**")

            st.caption(
                f"{chat['created']} · {len(chat['messages'])} messages"
            )

            if st.button("Open project →", key=f"project_{chat_id}"):

                st.session_state.active_chat = chat_id
                st.session_state.active_page = "AI Chat"
                st.rerun()


# =========================================================
# 11. ANALYTICS
# =========================================================

def analytics_page():

    st.markdown("### Analytics")

    st.caption("Your GrowthPilot usage overview for this session.")

    a, b, c = st.columns(3)

    a.metric("Conversations", len(st.session_state.chats))
    b.metric("Total Messages", total_messages())
    c.metric("AI Responses", total_responses())

    st.divider()

    st.info(
        "Historical analytics, credit consumption and API cost "
        "tracking will be connected to persistent storage later."
    )


# =========================================================
# 12. SETTINGS
# =========================================================

def settings_page():

    st.markdown("### Settings")

    st.caption("Manage your GrowthPilot workspace.")

    st.markdown("#### Workspace")

    st.text_input("Workspace name", value="GrowthPilot")

    st.selectbox(
        "Preferred writing style",
        ["Professional", "Friendly", "Creative", "Concise"]
    )

    st.markdown("#### AI Configuration")

    st.info(
        "Your OpenAI connection is configured through "
        "ai_engine.py and config.py."
    )

    st.markdown("#### Application")

    st.caption("GrowthPilot AI Business Workspace")
    st.caption("Built with Python, Streamlit and OpenAI.")


# =========================================================
# 13. PAGE ROUTING
# =========================================================

page = st.session_state.active_page

if page == "Dashboard":
    dashboard_page()

elif page == "AI Chat":
    chat_page()

elif page == "AI Tools":
    ai_tools_page()

elif page == "Content Studio":
    content_studio_page()

elif page == "Projects":
    projects_page()

elif page == "Analytics":
    analytics_page()

elif page == "Settings":
    settings_page()


# =========================================================
# 14. FOOTER
# =========================================================

st.markdown("""
<div class="gp-footer">
    GROWTHPILOT • AI BUSINESS WORKSPACE
    <br><br>
    AI-generated content should be reviewed before use.
</div>
""", unsafe_allow_html=True)