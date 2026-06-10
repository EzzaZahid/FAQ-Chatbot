import streamlit as st
from chatbot import FAQChatbot

st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="wide"
)

@st.cache_resource
def load_bot():
    return FAQChatbot("data/faq.csv")

bot = load_bot()

st.title("🤖 AI-Powered E-Commerce FAQ Chatbot")


st.markdown("""

Ask me about:

📦 Orders & Tracking

🛒 Shopping Cart

🚚 Shipping & Delivery

💳 Payments

🔄 Returns & Refunds

📞 Customer Support
""")



if "messages" not in st.session_state:
    st.session_state.messages = []

for role, message in st.session_state.messages:

    with st.chat_message(role):
        st.write(message)

prompt = st.chat_input(
    "Type your question here..."
)

if prompt:

    st.session_state.messages.append(
        ("user", prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = bot.get_response(prompt)

    st.session_state.messages.append(
        ("assistant", response)
    )

    with st.chat_message("assistant"):
        st.write(response)