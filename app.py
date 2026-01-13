import streamlit as st
import random

st.title("Number Guessing Game")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.finished = False
    st.session_state.msg = ""

guess = st.number_input("Enter your number:", 1, 100, 1)

if not st.session_state.finished:
    if st.button("Guess"):
        st.session_state.attempts += 1

        if guess < st.session_state.number:
            st.session_state.msg = "too low"
        elif guess > st.session_state.number:
            st.session_state.msg = "too high"
        else:
            st.session_state.msg = "🎉 Golu won"
            st.session_state.finished = True

st.write(st.session_state.msg)

if st.session_state.finished:
    st.write("Attempts:", st.session_state.attempts)

if st.button("Restart"):
    st.session_state.clear()
    st.rerun()
