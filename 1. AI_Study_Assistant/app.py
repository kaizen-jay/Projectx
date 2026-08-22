import streamlit as st
from database.db import *
from core.pdf_engine import *
from core.quiz import *
import pandas as pd
import plotly.express as px

init_db()
st.set_page_config(layout="wide")

if "user" not in st.session_state:
    st.title("AI Study Assistant")
    u=st.text_input("Username")
    p=st.text_input("Password",type="password")
    c1,c2=st.columns(2)
    with c1:
        if st.button("Login"):
            if login(u,p):
                st.session_state.user=u
                st.rerun()
    with c2:
        if st.button("Register"):
            register(u,p)
            st.success("Registered")
else:
    st.sidebar.write("Logged in:",st.session_state.user)
    pdf=st.file_uploader("Upload PDF",type=["pdf"])
    if pdf:
        text=extract_text(pdf)
        st.session_state.text=text

    tab1,tab2,tab3=st.tabs(["Ask","Quiz","Progress"])

    with tab1:
        q=st.text_input("Question")
        if st.button("Ask AI"):
            st.write(answer(q,st.session_state.get("text","")))

    with tab2:
        if st.button("Generate Quiz"):
            st.session_state.quiz=generate_quiz(st.session_state.get("text",""))
        if "quiz" in st.session_state:
            score=0
            total=len(st.session_state.quiz)
            wrong=[]
            for i,q in enumerate(st.session_state.quiz):
                st.write(q["question"])
                ans=st.radio("Choose",q["options"],key=i)
                if ans==q["answer"]:
                    score+=1
                else:
                    wrong.append(q["topic"])
            if st.button("Submit Quiz"):
                percent=(score/total)*100
                save_quiz(st.session_state.user,total,score,total-score,percent)
                st.metric("Score",f"{percent:.1f}%")
                st.write("Focus topics:",list(set(wrong)))
                for t in set(wrong):
                    st.write(f"YouTube: https://www.youtube.com/results?search_query={t} tutorial")

    with tab3:
        data=get_history(st.session_state.user)
        if len(data):
            df=pd.DataFrame(data,columns=["score"])
            fig=px.line(df,y="score")
            st.plotly_chart(fig)
