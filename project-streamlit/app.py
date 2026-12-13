"""
Study & Assignment Tracker (Streamlit)
Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This app lets you log study tasks or assignments, track priority levels,
and monitor your completion progress while keeping the 7-part structure.
"""

import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(page_title="Study & Task Tracker", page_icon="📚")

# ---------- 2. Memory (session_state) ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("A quick study & assignment planner built for Buildathon 2.")
    if st.button("Clear All Tasks"):
        st.session_state.tasks = []
        st.rerun()

# ---------- 4. Title ----------
st.title("📚 Study & Task Tracker")
st.caption("Organize your subjects, track priorities, and stay on top of deadlines.")

# ---------- 5. Inputs ----------
col1, col2 = st.columns([2, 1])
with col1:
    task_name = st.text_input("Task or Topic Name", placeholder="e.g., Complete Python Assignment")
with col2:
    subject = st.selectbox("Subject", ["Programming", "Mathematics", "Engineering", "Other"])

priority = st.select_slider("Priority Level", options=["Low", "Medium", "High"], value="Medium")

# ---------- 6. Action + logic ----------
if st.button("Add Task"):
    if task_name.strip():
        st.session_state.tasks.append({
            "Task": task_name.strip(),
            "Subject": subject,
            "Priority": priority,
            "Status": "Pending"
        })
        st.success(f"Added: {task_name}")
    else:
        st.warning("Please enter a task name first.")

# ---------- 7. Output ----------
st.divider()

total_tasks = len(st.session_state.tasks)
high_priority_count = sum(1 for t in st.session_state.tasks if t["Priority"] == "High")

m1, m2 = st.columns(2)
m1.metric("Total Tasks", total_tasks)
m2.metric("High Priority", high_priority_count)

st.subheader("Your Study List")
if st.session_state.tasks:
    st.table(st.session_state.tasks)
else:
    st.info("Nothing yet. Add a study task above!")
