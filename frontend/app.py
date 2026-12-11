import httpx
import streamlit as st
import re
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Website Intelligence AI",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:8000"

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

if "indexed_websites" not in st.session_state:
    st.session_state.indexed_websites = []

if "active_page" not in st.session_state:
    st.session_state.active_page = "3. Web Intelligence AI"

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #F3F6FA;
    color: #202B3C;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}

h1, h2, h3 {
    color: #1E293B !important;
    font-weight: 700 !important;
}

p, label, span {
    color: #475569;
}

/* Header */
.brand-header {
    background: linear-gradient(110deg, #E5F0FF, #E7F6F3, #F8F0E6);
    border: 1px solid #D8E4EF;
    border-radius: 18px;
    padding: 25px 30px;
    margin-bottom: 22px;
}

.brand-eyebrow {
    color: #3974A8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.brand-title {
    color: #172B45;
    font-size: 30px;
    font-weight: 800;
    margin: 0;
}

.brand-subtitle {
    color: #52677D;
    font-size: 14px;
    margin-top: 7px;
}

/* Navigation buttons */
div.stButton > button {
    border-radius: 11px;
    min-height: 48px;
    font-weight: 650;
    border: 1px solid #D5DFEA;
    background: #FFFFFF;
    color: #43546A;
    transition: none !important;
}

div.stButton > button[kind="primary"] {
    background: #245C91;
    border: 1px solid #245C91;
    color: white;
}

div.stButton > button:hover {
    border-color: #6E9BC4;
    color: #245C91;
}

/* Workspace */
.workspace {
    background: #FFFFFF;
    border: 1px solid #DCE5EE;
    border-radius: 18px;
    padding: 24px;
    margin-top: 20px;
}

.section-kicker {
    color: #4382B5;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

.muted {
    color: #718096;
    font-size: 14px;
}

/* Feature cards */
.feature-card {
    background: #F5F9FE;
    border: 1px solid #DCE8F4;
    border-radius: 13px;
    padding: 18px;
    min-height: 135px;
}

.feature-card.teal {
    background: #F0F8F6;
    border-color: #D6EAE4;
}

.feature-card.sand {
    background: #FAF6EF;
    border-color: #EEE2D0;
}

.feature-card h3 {
    font-size: 17px;
    margin-bottom: 7px;
}

.feature-card p {
    color: #64748B;
    font-size: 13px;
}

/* Chat area */
.chat-panel {
    background: #F7F9FC;
    border: 1px solid #E1E8F0;
    border-radius: 15px;
    padding: 16px;
    margin: 12px 0;
}

[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E4EAF1;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Inputs */
.stTextInput input {
    background: #FFFFFF !important;
    color: #1E293B !important;
    border: 1px solid #CBD8E5 !important;
    border-radius: 11px !important;
    min-height: 46px;
}

.stTextInput input:focus {
    border-color: #4D8DC2 !important;
    box-shadow: 0 0 0 1px #4D8DC2 !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #F4F8FC;
    border: 1px solid #DDE8F2;
    border-radius: 12px;
    padding: 15px;
}

/* Dividers and footer */
hr {
    border-color: #E2E8F0;
}

.footer {
    color: #91A0B1;
    text-align: center;
    font-size: 12px;
    padding-top: 22px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="brand-header">
    <div class="brand-eyebrow">WEBSITE INTELLIGENCE PLATFORM</div>
    <div class="brand-title">Website Intelligence AI</div>
    <div class="brand-subtitle">
        Turn website content into knowledge. Explore it through conversational RAG.
    </div>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# TOP MODULE NAVIGATION
# --------------------------------------------------

pages = [
    ("1. RAG Architecture", "🏗️"),
    ("2. Deployment", "☁️"),
    ("3. Web Intelligence AI", "🌐"),
    ("4. Evals", "📊"),
    ("5. AI Ops", "⚙️")
]

nav_columns = st.columns(5, gap="small")

for column, (page_name, icon) in zip(nav_columns, pages):
    with column:
        selected = st.session_state.active_page == page_name

        if st.button(
            f"{icon}  {page_name.split('. ', 1)[1]}",
            key=f"nav_{page_name}",
            type="primary" if selected else "secondary",
            use_container_width=True
        ):
            st.session_state.active_page = page_name
            st.rerun()

page = st.session_state.active_page

# --------------------------------------------------
# PAGE 1 - RAG ARCHITECTURE
# --------------------------------------------------

if page == "1. RAG Architecture":

    st.markdown("""
    <div class="workspace">
        <div class="section-kicker">SYSTEM DESIGN</div>
        <h2>RAG Architecture</h2>
        <p class="muted">
            How website information moves through the retrieval pipeline.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    steps = [
        ("01", "Website URL", "The user provides a website URL.", "#EAF2FC"),
        ("02", "Web Scraping", "HTTPX and BeautifulSoup extract readable content.", "#EAF7F4"),
        ("03", "Text Chunking", "Content is split into smaller overlapping chunks.", "#F8F2E9"),
        ("04", "Embeddings", "Sentence Transformers convert text into vectors.", "#EEF0FA"),
        ("05", "FAISS Vector Store", "Vectors are indexed for similarity retrieval.", "#EAF5F5")
    ]

    columns = st.columns(5, gap="small")

    for column, (number, title, description, color) in zip(columns, steps):
        with column:
            st.markdown(f"""
            <div style="
                background:{color};
                border:1px solid #DCE5EE;
                border-radius:14px;
                padding:17px;
                min-height:190px;">
                <div style="font-size:12px;font-weight:800;color:#4382B5;">
                    STEP {number}
                </div>
                <h3 style="font-size:17px;margin-top:18px;">{title}</h3>
                <p style="font-size:13px;color:#64748B;">{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="feature-card teal">
        <div class="section-kicker">CONVERSATIONAL RETRIEVAL</div>
        <h3>User Question → Retrieval → Answer</h3>
        <p>
            The question is used to retrieve relevant chunks from FAISS.
            Retrieved context and conversation history are passed to the
            Ollama language model to generate a grounded response with sources.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### Technology Stack")

    tech_columns = st.columns(5)
    technologies = [
        ("Backend", "FastAPI"),
        ("Scraping", "HTTPX + BeautifulSoup"),
        ("Embeddings", "Sentence Transformers"),
        ("Vector Store", "FAISS"),
        ("LLM", "Ollama")
    ]

    for column, (label, value) in zip(tech_columns, technologies):
        with column:
            st.metric(label, value)

# --------------------------------------------------
# PAGE 2 - DEPLOYMENT
# --------------------------------------------------

elif page == "2. Deployment":

    st.markdown("""
    <div class="workspace">
        <div class="section-kicker">INFRASTRUCTURE</div>
        <h2>Deployment</h2>
        <p class="muted">
            Current local environment and planned cloud deployment.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="section-kicker">CURRENT ENVIRONMENT</div>
            <h3>Local Development</h3>
            <p>FastAPI backend</p>
            <p>Streamlit frontend</p>
            <p>FAISS vector store</p>
            <p>Ollama local LLM</p>
            <p>Python virtual environment</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card sand">
            <div class="section-kicker">TARGET ENVIRONMENT</div>
            <h3>AWS Cloud</h3>
            <p>Cloud-hosted application</p>
            <p>Hosted backend services</p>
            <p>Managed model inference</p>
            <p>Production configuration</p>
            <p>Application monitoring</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info(
        "AWS deployment is planned. This application currently runs locally. "
        "We will implement the actual deployment after the core application is complete."
    )

# --------------------------------------------------
# PAGE 3 - WEB INTELLIGENCE AI
# --------------------------------------------------

elif page == "3. Web Intelligence AI":

    st.markdown("""
    <div class="workspace">
        <div class="section-kicker">YOUR WEBSITE, READY TO EXPLORE</div>
        <h2>Web Intelligence AI</h2>
        <p class="muted">
            Index one website and have a contextual conversation with its content.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Website ingestion area

    st.write("")
    st.markdown("### 01 · Website Knowledge Base")

    with st.container(border=True):

        website_url = st.text_input(
            "Website URL",
            placeholder="https://www.python.org/about/",
            key="website_url"
        )

        if st.button("🌐  Index Website", type="primary", use_container_width=True):

            if not website_url.strip():
                st.warning("Please enter a website URL.")

            else:
                try:
                    with st.spinner("Scraping and indexing website..."):

                        response = httpx.post(
                            f"{API_URL}/ingest",
                            json={"url": website_url},
                            timeout=180
                        )

                        response.raise_for_status()
                        data = response.json()

                    if data.get("status") == "success":

                        st.session_state.indexed_websites = [data]
                        st.session_state.chat_messages = []

                        st.success("Website successfully indexed!")

                    else:
                        st.error(data.get("message", "Indexing failed."))

                except httpx.HTTPError as error:
                    st.error(f"Website ingestion failed: {error}")

    websites = st.session_state.indexed_websites

    if websites:
        site = websites[-1]

        st.markdown(f"""
        <div class="feature-card teal">
            <div class="section-kicker">ACTIVE KNOWLEDGE SOURCE</div>
            <h3>🌐 {site.get("title", "Indexed Website")}</h3>
            <p>{site.get("url", "")}</p>
            <p><b>{site.get("total_chunks", 0)}</b> text chunks indexed and ready for retrieval.</p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.info("Index a website to activate your conversational knowledge base.")

    # Conversation area

    st.write("")
    st.markdown("### 02 · Conversational Intelligence")
    st.caption("Ask questions, explore answers and continue with follow-up questions.")

    with st.container(border=True):

        if not websites:
            st.markdown("""
            <div style="text-align:center;padding:45px 15px;">
                <div style="font-size:38px;">💬</div>
                <h3>Your conversation starts here</h3>
                <p style="color:#718096;">
                    Index a website above, then ask questions about its content.
                </p>
            </div>
            """, unsafe_allow_html=True)

        else:

            if not st.session_state.chat_messages:
                st.markdown("""
                <div style="text-align:center;padding:25px 10px;">
                    <div style="font-size:32px;">✨</div>
                    <h3>What would you like to know?</h3>
                    <p style="color:#718096;">
                        Your answers will be generated using the indexed website content.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            # Display conversation history

            for message in st.session_state.chat_messages:

                with st.chat_message(message["role"]):

                    st.markdown(message["content"])

                    if message["role"] == "assistant" and message.get("sources"):

                        with st.expander("📚 View Sources"):

                            for source in message["sources"]:

                                st.markdown(
                                    f"**{source.get('title', 'Website')}**"
                                )

                                st.caption(source.get("source", ""))

                                st.caption(
                                    f"Relevance score: {source.get('score', 'N/A')}"
                                )

                                st.divider()

            # Light chat input instead of Streamlit's black chat bar

            with st.form("conversation_form", clear_on_submit=True):

                user_question = st.text_input(
                    "Message",
                    placeholder="Ask a question about your indexed website...",
                    label_visibility="collapsed",
                    disabled=not bool(websites)
                )

                send_col, clear_col = st.columns([5, 1])

                with send_col:
                    send_message = st.form_submit_button(
                        "Send message  ➤",
                        type="primary",
                        use_container_width=True,
                        disabled=not bool(websites)
                    )

                with clear_col:
                    clear_chat = st.form_submit_button(
                        "Clear",
                        use_container_width=True,
                        disabled=not bool(st.session_state.chat_messages)
                    )

            if clear_chat:
                st.session_state.chat_messages = []
                st.rerun()

            if send_message and user_question.strip():

                history = [
                    {
                        "role": message["role"],
                        "content": message["content"]
                    }
                    for message in st.session_state.chat_messages
                ]

                st.session_state.chat_messages.append({
                    "role": "user",
                    "content": user_question
                })

                try:
                    with st.spinner("Searching website knowledge and generating answer..."):

                        response = httpx.post(
                            f"{API_URL}/ask",
                            json={
                                "question": user_question,
                                "top_k": 3,
                                "history": history
                            },
                            timeout=300
                        )

                        response.raise_for_status()
                        data = response.json()

                    answer = data.get("answer", "No answer received.")
                    sources = data.get("sources", [])

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except httpx.HTTPError as error:

                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": f"Chat request failed: {error}",
                        "sources": []
                    })

                st.rerun()

# --------------------------------------------------
# PAGE 4 - EVALUATION
# --------------------------------------------------

elif page == "4. Evals":

    st.title("RAG Evaluation")
    st.caption("Measure retrieval performance using Precision@K and MRR.")

    if st.button("Run Evaluation", type="primary"):

        with st.spinner("Running RAG evaluation..."):

            try:
                response = httpx.post(
                    f"{API_URL}/evaluate",
                    timeout=300
                )

                response.raise_for_status()
                data = response.json()

                metrics = data["metrics"]

                st.success("Evaluation completed successfully!")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Precision@3",
                    f"{metrics['precision_at_k']:.2f}"
                )

                col2.metric(
                    "MRR",
                    f"{metrics['mrr']:.2f}"
                )

                col3.metric(
                    "Test Questions",
                    metrics["total_questions"]
                )

                st.divider()
                st.subheader("Question-wise Results")

                for item in metrics["evaluations"]:

                    with st.expander(item["question"]):

                        st.write(
                            f"Precision: {item['precision']:.2f}"
                        )

                        st.write(
                            f"Reciprocal Rank: "
                            f"{item['reciprocal_rank']:.2f}"
                        )

                        for result in item["results"]:

                            st.write(
                                f"Rank {result['rank']} | "
                                f"Relevant: {result['relevant']} | "
                                f"Score: {result['score']:.3f}"
                            )

                            st.caption(result["content"])

            except Exception as error:
                st.error(f"Evaluation failed: {error}")
# --------------------------------------------------


elif page == "5. AI Ops":

    st.markdown("""
    <div class="workspace">
        <div class="section-kicker">OBSERVABILITY</div>
        <h2>AI Operations</h2>
        <p class="muted">
            Live application monitoring, query performance and system activity.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    log_file = Path("logs/rag_monitoring.log")

    if not log_file.exists():

        st.warning("No monitoring logs found. Ask a question in Web Intelligence AI first.")

    else:

        log_text = log_file.read_text(encoding="utf-8")

        entries = re.findall(
            r"Question: (.*?) \| Response Time: ([\d.]+)s \| Status: (\w+)",
            log_text
        )

        if not entries:

            st.info("No query records available yet.")

        else:

            total = len(entries)
            successful = sum(1 for entry in entries if entry[2] == "success")
            failed = sum(1 for entry in entries if entry[2] == "error")

            response_times = [float(entry[1]) for entry in entries]
            average_time = sum(response_times) / total

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Queries", total)
            col2.metric("Successful", successful)
            col3.metric("Failed", failed)
            col4.metric("Avg Response Time", f"{average_time:.2f}s")

            st.divider()

            st.subheader("Query History")

            for question, response_time, status in reversed(entries[-20:]):

                with st.container(border=True):

                    st.write(f"**Question:** {question}")
                    st.write(f"**Response Time:** {response_time}s")

                    if status == "success":
                        st.success("Status: Success")
                    else:
                        st.error(f"Status: {status}")

                    st.divider()

# --------------------------------------------------

st.markdown("""
<div class="footer">
    Website Intelligence AI · Conversational RAG Platform
</div>
""", unsafe_allow_html=True)
