import streamlit as st
import re
from pathlib import Path

st.set_page_config(
    page_title="RAG Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 RAG Monitoring Dashboard")

log_file = Path("logs/rag_monitoring.log")

if not log_file.exists():
    st.warning("No monitoring logs found.")
    st.stop()

log_text = log_file.read_text(encoding="utf-8")

entries = re.findall(
    r"Question: (.*?) \| Response Time: ([\d.]+)s \| Status: (\w+)",
    log_text
)

if not entries:
    st.info("No query records available yet.")
    st.stop()

total = len(entries)
successful = sum(1 for e in entries if e[2] == "success")
failed = total - successful

times = [float(e[1]) for e in entries]
average_time = sum(times) / total

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Queries", total)
col2.metric("Successful", successful)
col3.metric("Failed", failed)
col4.metric("Avg Response Time", f"{average_time:.2f}s")

st.divider()

st.subheader("Query History")

for question, response_time, status in reversed(entries):
    st.write(f"**Question:** {question}")
    st.write(f"**Response Time:** {response_time}s")
    st.write(f"**Status:** {status}")
    st.divider()