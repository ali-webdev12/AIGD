# streamlit run app.py

import streamlit as st
import httpx


st.set_page_config(
    page_title="hiiii",
    layout="centered",
    page_icon="💬",
    initial_sidebar_state="expanded",
)
api_url= "http://127.0.0.1:3000"
st.title("chatbot")

st.markdown("""
<style>
    .stChatMessage, .stChatMessage p {
        direction: rtl;
        text-align: right;
    }

    .stChatMessage pre, .stChatMessage code {
        direction: ltr;
        text-align: left;
    }
</style>
""", unsafe_allow_html=True)


if "current_con_id" not in st.session_state:
    st.session_state.current_con_id = 0
if "messages" not in st.session_state:
    st.session_state.messages = []





def get_messages() -> list:
    try:
        id_con_messages = st.session_state.current_con_id
        res = httpx.get(url=api_url + f"/get_messages?id_con={id_con_messages}")
        if res.status_code == 200:
            data = res.json()
            return data["messages"][-20:]
        st.error(f"خطأ من السيرفر: {res.status_code}")
        return []
    except httpx.RequestError:
        st.error("تعذر الاتصال بسيرفر FastAPI. تأكد من تشغيله.")
        

def create_con():
    try:
        res = httpx.post(url=api_url + f"/create_con")
        if res.status_code == 200:
            data = res.json()
            st.session_state.current_con_id = data["id_con"]
            st.session_state.messages = []
            st.rerun()
    except httpx.RequestError:
        st.error("تعذر الاتصال بسيرفر FastAPI. تأكد من تشغيله.")

def render_con_item(con_data : dict):
    id_con : int = con_data["id"]
    con_column, delete_column = st.columns([7,2])
    is_active : bool = (con_data["id"] == st.session_state.current_con_id)
    button_type : str = "primary" if is_active else "secondary"

    with con_column:
        name_con : str = con_data["title"]
        
        if st.button(name_con, key=f"con_{id_con}", use_container_width=True, type=button_type):
            st.session_state.current_con_id = id_con
            st.session_state.messages = get_messages()
            st.rerun()
    with delete_column:
        if st.button("🗑️", use_container_width=True, key=id_con, type=button_type):
            delete_con(id_con)
            st.rerun()

def delete_con(id_con):
    try:
        res = httpx.delete(url=api_url + f"/delete_con/{id_con}")
        if res.status_code == 200:
            st.session_state.messages = []
            st.session_state.current_con_id = 0
            st.rerun()
    except httpx.RequestError:
        st.error("تعذر الاتصال بسيرفر FastAPI. تأكد من تشغيله.")


def show_cons():
    
    try:
        res = httpx.get(url=api_url + "/get_cons")
        if res.status_code == 200:
            data : dict = res.json()
            for con_data in data["cons"]:
                render_con_item(con_data)


    except httpx.RequestError:
        st.error("تعذر الاتصال بالخادم لجلب المحادثات.")

with st.sidebar:
    st.title("محادثات")

    if st.button("➕ محادثة جديدة", use_container_width=True):
        create_con()
    st.divider()

    st.subheader("سجل محادثات")
    show_cons()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("تكلم...")
if user_input:
    st.session_state.messages.append({"role" : "user", "content" : user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    payload = {
        "model" : "groq",
        "clint_message" : user_input,
        "history" : st.session_state.messages,
        "id_con" : st.session_state.current_con_id
    }

    with st.chat_message("assistant"):
        with st.spinner("جاري التفكير..."):
            try:
                res = httpx.post(api_url+"/send_message", json=payload, timeout=30.0)
                if res.status_code == 200:
                    data : dict = res.json()
                    bot_reply = data.get("reply", "cannot find key of dict!")
                else:
                    error : str = res.json().get("detail", "error in res")
                    st.session_state.last_error = error
                    st.rerun()
            except Exception as err:
                error : str = f"خطا في اتصال : {str(err)}"
                st.session_state.last_error = error
                st.rerun()

            st.markdown(bot_reply)
            st.session_state.messages.append({"role" : "assistant", "content" : bot_reply})

if "last_error" in st.session_state:
    st.error(st.session_state.last_error)
    st.session_state.pop("last_error", None)