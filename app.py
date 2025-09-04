import streamlit as st

st.title("📝 To-Do List App")

#Initialize session state for tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

new_task = st.text_input("Add a new task:")

if st.button("➕ Add Task"):
    if new_task:
        st.session_state.tasks.append({"task": new_task, "done": False})
        st.success(f"Task '{new_task}' added!")
    else:
        st.warning("Please enter a task before adding.")

#show tasks
st.subheader("Your Tasks")
for i, task in enumerate(st.session_state.tasks):
    cols = st.columns([0.1, 0.7, 0.2])
    done = cols[0].checkbox("", value=task["done"], key=f"done_{i}")
    if done:
        st.session_state.tasks[i]["done"] = True
    else:
        st.session_state.tasks[i]["done"] = False

    cols[1].write(f"✅ {task['task']}" if task["done"] else task["task"])

    if cols[2].button("🗑️ Delete", key=f"del_{i}"):
        st.session_state.tasks.pop(i)
        st.experimental_rerun()
