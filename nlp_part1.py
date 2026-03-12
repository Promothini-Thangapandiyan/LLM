import string
from collections import Counter
import nltk
from nltk.tokenize import word_tokenize

# Make sure to uncomment and run this once if 'punkt' is not downloaded locally
nltk.download('punkt_tab', quiet=True) # using punkt_tab for safe download
nltk.download('punkt', quiet=True)

def nlp_theory_and_preprocessing():
    print("======================================================")
    print(" PART 1: INTRODUCTION TO NLP & NEURAL MODELS")
    print("======================================================")
    print("[THEORY COVERAGE]")
    print("- NLP Pipeline: Text Preprocessing -> Tokenization -> Embeddings -> Model -> Output.")
    print("- Applications: Machine Translation, Sentiment Analysis, Text Generation.")
    print("- Neural Models: ")
    print("    * CNN: Extracts local features/patterns in text (like n-grams).")
    print("    * RNN/LSTM/GRU: Processes text sequentially; LSTMs/GRUs solve vanishing memory issues.")
    print("- Evolution: Transitioned from Recurrent models (LSTM) to Attention-based LLMs (Transformers).")
    print("- Modern LLMs: ")
    print("    * BERT (Bidirectional, great for understanding context)")
    print("    * GPT (Autoregressive, great for generating text)")
    print("    * LLaMA (Meta's highly efficient open-source models)\n")
    
    print("======================================================")
    print(" HANDS-ON: PREPROCESSING & FREQUENCY ANALYSIS")
    print("======================================================")
    
    text = "The evolution of NLP! From traditional Neural Language Models (CNN, RNN, LSTM) to Large Language Models (LLMs) like GPT, BERT, and LLaMA, AI has changed. NLP is fascinating, and LLMs are revolutionizing NLP."
    print("--- ORIGINAL TEXT ---")
    print(text, "\n")

    # Hands-on 1: Lowercasing
    text_lower = text.lower()
    print("--- 1. LOWERCASING ---")
    print(text_lower, "\n")

    # Hands-on 2: Removing Punctuation
    text_cleaned = text_lower.translate(str.maketrans('', '', string.punctuation))
    print("--- 2. REMOVING PUNCTUATION ---")
    print(text_cleaned, "\n")

    # Hands-on 3: Tokenization using NLTK
    try:
        tokens = word_tokenize(text_cleaned)
    except LookupError:
        tokens = text_cleaned.split() # Fallback if punkt is missing
        
    print("--- 3. TOKENIZATION ---")
    print(tokens, "\n")

    # Hands-on 4: Simple Word Frequency Analysis
    word_freq = Counter(tokens)
    print("--- 4. WORD FREQUENCY ANALYSIS ---")
    print("Top 5 most common words:")
    for word, count in word_freq.most_common(5):
        print(f" - '{word}': {count} times")

if __name__ == "__main__":
    nlp_theory_and_preprocessing()
