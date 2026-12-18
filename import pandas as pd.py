import pandas as pd
import nltk
import re
from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# Download stopwords
nltk.download('stopwords')

# Alternative dataset URL
dataset_url = "https://raw.githubusercontent.com/dD2405/Twitter_Sentiment_Analysis/master/train.csv"

# Load dataset
df = pd.read_csv(dataset_url, encoding='latin-1')

# Preview dataset
print(df.head())

# Data Cleaning
df = df[['label', 'tweet']]
df.rename(columns={'tweet': 'message'}, inplace=True)

# Convert labels ('spam' or 'ham') to 0 and 1
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

# Text Preprocessing
