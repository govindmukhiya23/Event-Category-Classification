"""
Demo Script - Event Classification Prediction
Shows how to use trained models for new event predictions
"""

import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download NLTK data if needed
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

class EventPredictor:
    """Predict event categories for new events"""
    
    def __init__(self):
        # Load saved models
        print("Loading models...")
        self.vectorizer = joblib.load('tfidf_vectorizer.pkl')
        self.lr_model = joblib.load('logistic_regression.pkl')
        self.svm_model = joblib.load('svm.pkl')
        
        # Initialize preprocessing tools
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        print("✓ Models loaded successfully!\n")
        
    def preprocess_text(self, text):
        """Apply same preprocessing as training"""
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
    
    def predict(self, title, description, model='lr'):
        """
        Predict event category
        
        Args:
            title: Event title
            description: Event description
            model: 'lr' for Logistic Regression or 'svm' for SVM
        
        Returns:
            Predicted category and probability
        """
        # Combine title and description
        text = title + ' ' + description
        
        # Preprocess
        processed_text = self.preprocess_text(text)
        
        # Vectorize
        vectorized = self.vectorizer.transform([processed_text])
        
        # Select model
        selected_model = self.lr_model if model == 'lr' else self.svm_model
        
        # Predict
        prediction = selected_model.predict(vectorized)[0]
        probability = selected_model.predict_proba(vectorized)[0]
        
        # Get probability for predicted class
        classes = selected_model.classes_
        pred_prob = probability[list(classes).index(prediction)]
        
        return prediction, pred_prob, dict(zip(classes, probability))

def demo():
    """Run demonstration predictions"""
    
    # Initialize predictor
    predictor = EventPredictor()
    
    # Test events
    test_events = [
        {
            'title': 'Machine Learning Workshop',
            'description': 'Learn about artificial intelligence and neural networks with hands-on coding sessions'
        },
        {
            'title': 'Classical Dance Performance',
            'description': 'Experience the beauty of traditional Bharatanatyam dance celebrating our cultural heritage'
        },
        {
            'title': 'Annual Marathon',
            'description': 'Join us for a 10K run promoting fitness and healthy lifestyle'
        },
        {
            'title': 'Meditation Retreat',
            'description': 'Spiritual gathering for inner peace and divine blessings through prayer and meditation'
        },
        {
            'title': 'Hackathon 2024',
            'description': 'Build innovative software solutions in this 24-hour coding competition'
        },
        {
            'title': 'Folk Music Festival',
            'description': 'Celebrate ethnic traditions with music performances from various cultures'
        }
    ]
    
    print("="*70)
    print("EVENT CATEGORY PREDICTION DEMO")
    print("="*70)
    
    for i, event in enumerate(test_events, 1):
        print(f"\n{i}. Event: {event['title']}")
        print(f"   Description: {event['description']}")
        
        # Predict with Logistic Regression
        category, confidence, all_probs = predictor.predict(
            event['title'], 
            event['description'], 
            model='lr'
        )
        
        print(f"\n   🎯 Predicted Category: {category}")
        print(f"   ✓ Confidence: {confidence*100:.2f}%")
        
        # Show all probabilities
        print(f"\n   All Category Probabilities:")
        for cat, prob in sorted(all_probs.items(), key=lambda x: x[1], reverse=True):
            bar = '█' * int(prob * 30)
            print(f"      {cat:12} {prob*100:5.2f}% {bar}")
        
        print("-" * 70)

if __name__ == "__main__":
    demo()
