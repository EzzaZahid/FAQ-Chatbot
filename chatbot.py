import pandas as pd
import random

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class FAQChatbot:

    def __init__(self, faq_file):

        self.df = pd.read_csv(faq_file)

        self.questions = self.df["Question"].tolist()
        self.answers = self.df["Answer"].tolist()

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.question_embeddings = self.model.encode(
            self.questions
        )

    def get_response(self, user_question):

        query = user_question.lower().strip()

        # Greetings
        greetings = [
            "hi",
            "hello",
            "hey",
            "assalamualaikum",
            "salam",
            "good morning",
            "good afternoon",
            "good evening"
        ]

        if query in greetings:
            return (
                "Hello 👋 Welcome to our E-Commerce Support Assistant. "
                "How can I help you today?"
            )

        # Thanks
        thanks = [
            "thanks",
            "thank you",
            "thx",
            "thanks a lot"
        ]

        if query in thanks:
            return (
                "You're welcome 😊. "
                "Feel free to ask anything else."
            )

        # Goodbye
        goodbye = [
            "bye",
            "goodbye",
            "see you",
            "take care"
        ]

        if query in goodbye:
            return (
                "Goodbye 👋 Have a wonderful day."
            )

        # Help
        help_queries = [
            "help",
            "what can you do",
            "services",
            "how can you help me"
        ]

        if query in help_queries:
            return """
I can help with:

• Orders
• Shipping
• Tracking
• Payments
• Refunds
• Returns
• Product Information
• Coupons
• Account Management
• Customer Support
"""

        user_embedding = self.model.encode(
            [user_question]
        )

        similarities = cosine_similarity(
            user_embedding,
            self.question_embeddings
        )

        best_index = similarities.argmax()

        score = similarities[0][best_index]

        if score < 0.25:

            fallbacks = [
                "I'm sorry, I couldn't find information about that.",
                "Could you rephrase your question?",
                "I don't have an answer for that yet. Please contact customer support.",
                "I couldn't understand your question. Try asking differently."
            ]

            return random.choice(fallbacks)

        return self.answers[best_index]