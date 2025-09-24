import streamlit as st
import functions

todos =  functions.get_todos()

def add_todo():
    local_todo = st.session_state["add_todo"]
    todos.append(local_todo+'\n')
    functions.write_todos(todos)


st.title("My ToDo App")
st.subheader("App to plan my day")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo,key = str(index))
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[str(index)]
        st.rerun()

st.text_input(label="",placeholder="Add a todo to your list", on_change=add_todo, key="add_todo")

#st.session_state