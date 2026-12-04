import streamlit as st
from pathlib import Path
from server import organize_downloads

st.set_page_config(page_title="Smart Folder Cleaner", page_icon="🧹")
st.title("🧹 Smart AI Folder Cleaner")
st.write("One-click & MCP-powered file organizer for your Windows Downloads.")

downloads = Path.home() / "Downloads"
files = [f for f in downloads.iterdir() if f.is_file()]

st.metric("Messy Files Waiting in Downloads", len(files))

if st.button("✨ Organize My Downloads Now", type="primary"):
    result = organize_downloads()
    st.balloons()
    st.success(result)