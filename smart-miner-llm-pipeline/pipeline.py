# LLM-based text mining pipeline (simplified demo)
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

def load_data(path):
    return pd.read_csv(path)

def extract_keywords(texts):
    vec = TfidfVectorizer(max_features=5, stop_words='english')
    X = vec.fit_transform(texts)
    return vec.get_feature_names_out()

if __name__ == "__main__":
    df = load_data("data/sample_docs.csv")
    keywords = extract_keywords(df['text'])
    print("Top keywords:", keywords)
