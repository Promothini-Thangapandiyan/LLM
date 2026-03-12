import warnings
warnings.filterwarnings('ignore') # Suppress warning logs for cleaner output
from transformers import pipeline

def llm_theory_and_generation():
    print("======================================================")
    print(" PART 2: TEXT REPRESENTATION & LANGUAGE MODELS")
    print("======================================================")
    print("[THEORY COVERAGE]")
    print("- Text Representation: Moved from sparse numerical matrices (TF-IDF) to dense semantic Word Embeddings (Word2Vec, Embeddings).")
    print("- Transformers: Replaced RNNs by processing tokens simultaneously using 'Self-Attention'.")
    print("- How LLMs Generate Text: Given context, they calculate the statistical probability of the next word to construct sentences autoregressively.")
    print("- Pre-trained Models & Transfer Learning: Massive generalized models are fine-tuned on smaller datasets for specific tasks.\n")
    
    print("======================================================")
    print(" HANDS-ON: LOADING MODELS & GENERATING TEXT")
    print("======================================================")
    
    print("Loading pre-trained model: 'gpt2' (Open-source generative LLM)...")
    try:
        generator = pipeline('text-generation', model='gpt2')
        print("Model loaded successfully!\n")
        
        prompt_1 = "The impact of Large Language Models on modern technology is"
        print(f"--- PROMPT 1 ---\n\"{prompt_1}\"")
        output_1 = generator(prompt_1, max_new_tokens=25, num_return_sequences=1, pad_token_id=50256)
        print(f"\n--- OUTPUT 1 ---\n{output_1[0]['generated_text']}\n")

        prompt_2 = "By utilizing word embeddings and attention mechanisms, Transformers can"
        print(f"--- PROMPT 2 ---\n\"{prompt_2}\"")
        output_2 = generator(prompt_2, max_new_tokens=25, num_return_sequences=1, pad_token_id=50256)
        print(f"\n--- OUTPUT 2 ---\n{output_2[0]['generated_text']}\n")

    except Exception as e:
        print(f"Error loading model or generating text. Ensure 'transformers' and 'torch' are installed. Error: {e}")

if __name__ == "__main__":
    llm_theory_and_generation()
