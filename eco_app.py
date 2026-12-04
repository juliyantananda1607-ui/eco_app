import streamlit as st
import pandas as pd
if "page" not in st.session_state:
    st.session_state["page"] = "home"
page = st.session_state["page"]
name = st.session_state.get("name", "Friend")
score = st.session_state.get("score", 0)

if page == "home":
    st.title("Eco Sorting Club")
    name_input = st.text_input("Your name")
    code = st.text_input("Class code (hint: eco123)", type="password")
    if st.button("Enter"):
        if name_input and code == "eco123":
            st.session_state["name"] = name_input
            st.session_state["page"] = "game"
            st.rerun()
        else:
            st.error("Type your name and the right class code.")

elif page == "game":
    st.title(f"Sort the trash, {name}!")
    bins = ["Organic", "Plastic", "Paper"]
    items = {
        "Banana peel": "Organic",
        "Plastic bottle": "Plastic",
        "Newspaper": "Paper",
        "Apple core": "Organic",
    }
    points = 0
    for item, answer in items.items():
        pick = st.selectbox(item, bins, index=None)
        if pick == answer:
            points += 1
    if st.button("Finish and see my dashboard"):
        st.session_state["score"] = points
        st.session_state["page"] = "dashboard"
        st.rerun()

elif page == "dashboard":
    st.title(f"Hello, {name}!")
    st.metric("Your trash score", f"{score} / 4")
    st.progress(score / 4)
    data = pd.DataFrame({"Bin": ["Organic", "Plastic", "Paper"], "Items": [12, 8, 5]})
    st.bar_chart(data, x="Bin", y="Items")
    left, right = st.columns(2)
    if left.button("Play again"):
        st.session_state["page"] = "game"
        st.rerun()
    if right.button("Exit"):
        st.session_state["page"] = "exit"
        st.rerun()

else:
    st.title("Goodbye!")
    st.write(f"Thank you, {name}. Your score was {score} / 4.")
    message = st.text_area("Say something: what did you learn today?")
    if st.button("Send"):
        st.success("Thank you! Keep our planet clean.")
        st.balloons()