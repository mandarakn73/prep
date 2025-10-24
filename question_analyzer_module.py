import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from collections import Counter
import re
import warnings
warnings.filterwarnings('ignore')

try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("Warning: PyPDF2 not available. PDF extraction will be limited.")


class QuestionAnalyzer:
    """Analyze previous year question papers using TF-IDF and NLP"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 3),
            min_df=1
        )
        
        # Common topics/keywords for different subjects
        self.physics_topics = [
            'mechanics', 