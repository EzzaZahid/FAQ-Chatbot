import streamlit as st


def load_css():

    st.markdown(
        """
        <style>

        .main {
            padding-top: 1rem;
        }

        .stChatMessage {
            border-radius: 12px;
            padding: 10px;
        }

        h1 {
            text-align: center;
        }

        .title {
            text-align: center;
            font-size: 40px;
            font-weight: bold;
            margin-bottom: 10px;
        }

        .subtitle {
            text-align: center;
            color: gray;
            margin-bottom: 20px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def header():

    st.markdown(
        """
        <div class="title">
            🤖 AI FAQ Chatbot
        </div>

        <div class="subtitle">
            E-Commerce Customer Support Assistant
        </div>
        """,
        unsafe_allow_html=True
    )