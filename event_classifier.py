"""
Event Category Classification Model
Complete ML pipeline with preprocessing, training, and evaluation
"""

import pandas as pd
import numpy as np
import re
import string
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class EventClassifier:
    """Event Category Classification Pipeline"""
    
    def __init__(self):
        self.vectorizer = None
        self.models = {}
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
    def preprocess_text(self, text):
        """
        NLP Preprocessing Pipeline:
        1. Lowercase conversion
        2. Remove special characters and digits
        3. Tokenization
        4. Remove stopwords
        5. Lemmatization
        """
        # Lowercase
        text = text.lower()
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenization
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        tokens = [
            self.lemmatizer.lemmatize(token) 
            for token in tokens 
            if token not in self.stop_words and len(token) > 2
        ]
        
        return ' '.join(tokens)
    
    def prepare_data(self, df):
        """Combine title and description, then preprocess"""
        # Combine title and description
        df['text'] = df['title'] + ' ' + df['description']
        
        # Apply preprocessing
        print("Preprocessing text data...")
        df['processed_text'] = df['text'].apply(self.preprocess_text)
        
        return df
    
    def vectorize_text(self, X_train, X_test):
        """Convert text to TF-IDF vectors"""
        print("Vectorizing text using TF-IDF...")
        
        # Initialize TF-IDF Vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),  # Unigrams and bigrams
            min_df=2,
            max_df=0.8
        )
        
        # Fit and transform training data
        X_train_vec = self.vectorizer.fit_transform(X_train)
        
        # Transform test data
        X_test_vec = self.vectorizer.transform(X_test)
        
        return X_train_vec, X_test_vec
    
    def train_models(self, X_train, y_train):
        """Train multiple classification models"""
        print("\nTraining models...")
        
        # Logistic Regression
        print("1. Training Logistic Regression...")
        lr_model = LogisticRegression(
            max_iter=1000,
            random_state=42,
            multi_class='multinomial',
            solver='lbfgs'
        )
        lr_model.fit(X_train, y_train)
        self.models['Logistic Regression'] = lr_model
        
        # SVM
        print("2. Training SVM...")
        svm_model = SVC(
            kernel='linear',
            random_state=42,
            probability=True
        )
        svm_model.fit(X_train, y_train)
        self.models['SVM'] = svm_model
        
        print("Models trained successfully!")
        
    def evaluate_models(self, X_test, y_test):
        """Evaluate all trained models"""
        results = {}
        
        print("\n" + "="*60)
        print("MODEL EVALUATION RESULTS")
        print("="*60)
        
        for model_name, model in self.models.items():
            # Predictions
            y_pred = model.predict(X_test)
            
            # Metrics
            accuracy = accuracy_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred, average='weighted')
            
            results[model_name] = {
                'accuracy': accuracy,
                'f1_score': f1,
                'predictions': y_pred,
                'classification_report': classification_report(y_test, y_pred),
                'confusion_matrix': confusion_matrix(y_test, y_pred)
            }
            
            # Print results
            print(f"\n{model_name}:")
            print(f"  Accuracy:  {accuracy:.4f}")
            print(f"  F1-Score:  {f1:.4f}")
            print(f"\nClassification Report:")
            print(results[model_name]['classification_report'])
        
        print("="*60)
        
        return results
    
    def plot_confusion_matrices(self, results, categories):
        """Plot confusion matrices for all models"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        for idx, (model_name, result) in enumerate(results.items()):
            cm = result['confusion_matrix']
            sns.heatmap(
                cm, 
                annot=True, 
                fmt='d', 
                cmap='Blues',
                xticklabels=categories,
                yticklabels=categories,
                ax=axes[idx]
            )
            axes[idx].set_title(f'{model_name}\nConfusion Matrix')
            axes[idx].set_ylabel('True Label')
            axes[idx].set_xlabel('Predicted Label')
        
        plt.tight_layout()
        plt.savefig('confusion_matrices.png', dpi=300, bbox_inches='tight')
        print("\nConfusion matrices saved as 'confusion_matrices.png'")
        
    def plot_metrics_comparison(self, results):
        """Plot model comparison"""
        models = list(results.keys())
        accuracies = [results[m]['accuracy'] for m in models]
        f1_scores = [results[m]['f1_score'] for m in models]
        
        x = np.arange(len(models))
        width = 0.35
        
        fig, ax = plt.subplots(figsize=(10, 6))
        bars1 = ax.bar(x - width/2, accuracies, width, label='Accuracy', alpha=0.8)
        bars2 = ax.bar(x + width/2, f1_scores, width, label='F1-Score', alpha=0.8)
        
        ax.set_xlabel('Models', fontsize=12)
        ax.set_ylabel('Score', fontsize=12)
        ax.set_title('Model Performance Comparison', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(models)
        ax.legend()
        ax.set_ylim([0, 1.1])
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.3f}',
                       ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        plt.savefig('model_comparison.png', dpi=300, bbox_inches='tight')
        print("Model comparison plot saved as 'model_comparison.png'")
        
    def save_models(self):
        """Save trained models and vectorizer"""
        joblib.dump(self.vectorizer, 'tfidf_vectorizer.pkl')
        for model_name, model in self.models.items():
            filename = model_name.lower().replace(' ', '_') + '.pkl'
            joblib.dump(model, filename)
        print("\nModels saved successfully!")

def main():
    # Load dataset
    print("Loading dataset...")
    df = pd.read_csv('event_dataset.csv')
    
    print(f"Dataset loaded: {len(df)} samples")
    print(f"Categories: {df['category'].unique()}")
    print(f"\nCategory distribution:")
    print(df['category'].value_counts())
    
    # Initialize classifier
    classifier = EventClassifier()
    
    # Preprocess data
    df = classifier.prepare_data(df)
    
    # Split data
    print("\nSplitting data (80% train, 20% test)...")
    X = df['processed_text']
    y = df['category']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=0.2, 
        random_state=42,
        stratify=y
    )
    
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")
    
    # Vectorize text
    X_train_vec, X_test_vec = classifier.vectorize_text(X_train, X_test)
    
    # Train models
    classifier.train_models(X_train_vec, y_train)
    
    # Evaluate models
    results = classifier.evaluate_models(X_test_vec, y_test)
    
    # Generate visualizations
    categories = sorted(df['category'].unique())
    classifier.plot_confusion_matrices(results, categories)
    classifier.plot_metrics_comparison(results)
    
    # Save models
    classifier.save_models()
    
    # Save results to file
    with open('model_results.txt', 'w') as f:
        f.write("="*60 + "\n")
        f.write("EVENT CATEGORY CLASSIFICATION - MODEL RESULTS\n")
        f.write("="*60 + "\n\n")
        
        for model_name, result in results.items():
            f.write(f"\n{model_name}:\n")
            f.write(f"  Accuracy:  {result['accuracy']:.4f}\n")
            f.write(f"  F1-Score:  {result['f1_score']:.4f}\n")
            f.write(f"\nClassification Report:\n")
            f.write(result['classification_report'])
            f.write("\n" + "="*60 + "\n")
    
    print("\nResults saved to 'model_results.txt'")
    
    return classifier, results

if __name__ == "__main__":
    classifier, results = main()
    print("\n✓ Training and evaluation complete!")
