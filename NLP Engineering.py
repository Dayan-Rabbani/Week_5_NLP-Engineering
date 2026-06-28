# Import libraries
import spacy
import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required datasets
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Sample social media posts
posts = [
    "Artificial Intelligence is changing healthcare by helping doctors diagnose diseases faster.",
    "Machine learning improves recommendation systems on shopping websites.",
    "Natural Language Processing helps chatbots understand human language.",
    "Students use Python for data science and AI projects."
]

# English stopwords
stop_words = set(stopwords.words("english"))

# Process each post
for i, post in enumerate(posts, start=1):

    print("-" * 10)
    print(" Post", i)
    print("-" * 10)
    print("\nOriginal Post:")
    print(post)

    # Tokenization
    tokens = word_tokenize(post)
    print("\nTokens:")
    print(tokens)

    # Stopword Removal
    filtered_words = []

    for word in tokens:
        if word.lower() not in stop_words and word.isalpha():
            filtered_words.append(word)
    print("\nAfter Removing Stopwords:")
    print(filtered_words)

    # Keyword Extraction
    doc = nlp(post)
    keywords = []
    for token in doc:
        if (
            token.is_alpha
            and not token.is_stop
            and token.pos_ in ["NOUN", "PROPN", "ADJ"]
        ):
            keywords.append(token.text)
    print("\nExtracted Keywords:")
    print(keywords)
print("\nTask Completed Successfully.")

