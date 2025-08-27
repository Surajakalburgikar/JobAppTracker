import streamlit as st
from pathlib import Path

st.set_page_config(page_title='Job Application Tracker', layout='wide')
st.title('Job Application Tracker (Static web page)')

html_path = Path(__file__).parent / 'index.html'

if html_path.exists():
    html = html_path.read_text(encoding='utf-8')
    st.components.v1.html(html, height=800, scrolling=True)
else:
    st.error('index.html not found. Save index.html in the same folder as this Streamlit app.')
