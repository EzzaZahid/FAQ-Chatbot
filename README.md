# AI-Powered E-Commerce FAQ Chatbot

## Overview

This project is an AI-powered FAQ chatbot developed for answering common e-commerce customer support queries. The chatbot uses Natural Language Processing (NLP) and Semantic Search to understand user questions and return the most relevant answers from a predefined FAQ knowledge base.

Instead of relying on exact keyword matching, the chatbot uses Sentence Transformers and Cosine Similarity to identify the FAQ that is semantically closest to the user's query.

---

## Features

* Semantic Search
* Intent Matching
* Interactive Chat Interface
* E-Commerce FAQ Knowledge Base
* Greetings and Help Intents
* Refund and Return Support
* Shipping and Delivery Information
* Account Management Assistance
* Customer Support Information

---

## Technologies Used

* Python
* Streamlit
* Sentence Transformers
* Scikit-Learn
* Pandas

---

## AI Model

Model Used:

all-MiniLM-L6-v2

This model converts user questions and FAQ questions into embeddings. Cosine Similarity is then used to find the most relevant answer.

---

## Project Structure

FAQ-Chatbot/

├── data/

│   └── faq.csv

├── app.py

├── chatbot.py

├── ui.py

├── preprocess.py

├── requirements.txt

├── README.md

└── .gitignore

---

## Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/FAQ-Chatbot.git

2. Navigate to project folder

cd FAQ-Chatbot

3. Create virtual environment

python -m venv venv

4. Activate virtual environment

Windows:

venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

---

## Running the Application

streamlit run app.py

---

## Example Questions

* Where is my package?
* How do I place an order?
* How do I add items to my cart?
* What is express shipping?
* What is standard shipping?
* How can I request a refund?
* How do I return a product?
* What are your business hours?
* How can I contact support?

---

## Future Improvements

* Multi-language support
* Voice-based interaction
* Integration with real databases
* Integration with live customer support systems
* Advanced Retrieval-Augmented Generation (RAG)

---

## Author

Developed as part of an AI Internship Project.
