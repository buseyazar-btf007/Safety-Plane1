import streamlit as st
import core

st.set_page_config(page_title="Safety Plane", layout="centered")
st.title("🛡 Safety Plane")

state = core.get_state()

st.write("### System Status")
if state["locked"]:
    st.error("🔒 LOCKED")
else:
    st.success("🟢 UNLOCKED")

if st.button("🔒 LOCK"):
    core.lock()

if st.button("🔓 UNLOCK"):
    core.unlock()

if st.button("🚨 EMERGENCY"):
    core.emergency()

st.write("### Log Mirror")
for l in state["log"][-10:]:
    st.write(l)
