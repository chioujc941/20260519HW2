import streamlit as st
st.set_page_config(page_title="微型 TimeTree", layout="wide")
with st.sidebar:
    st.write("Jessie 行事曆網頁")
    st.radio("選擇群組", ["工作", "家庭", "朋友"])

col_left, col_right = st.columns([1, 2], gap="large")

with col_left:
    with st.container(border=True):
        st.write("檢視區")
        tag = st.pills(
              "行程屬性",
              ["#工作", "#家庭", "#緊急"]
            )
        note = st.text_area(
              "行程備忘錄 / 詳細說明"
            )

with col_right: 
    with st.container(border=True): 
      st.write("提醒區")
      is_open = st.toggle(
                  "開啟 24H 郵件自動發信通知",
                  value=True
                )
      mins = st.number_input(
             "行程開始前幾分鐘提醒？",
             min_value=0, max_value=60,
             value=15
            )
