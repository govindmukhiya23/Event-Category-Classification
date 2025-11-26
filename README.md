# Event Category Classification - AI/ML Developer Skill Test

## 📋 Project Overview

This project implements a machine learning solution to classify events into four categories:
- **Technical** (AI workshops, hackathons, tech conferences)
- **Cultural** (art exhibitions, music concerts, traditional festivals)
- **Sports** (tournaments, competitions, fitness events)
- **Devotional** (prayer meetings, spiritual retreats, religious ceremonies)

## 🎯 Features

✅ **Synthetic Dataset Creation** - 250 balanced samples with realistic event data
✅ **NLP Preprocessing Pipeline** - Complete text cleaning, tokenization, and vectorization
✅ **Multiple ML Models** - Logistic Regression & SVM implementations
✅ **Comprehensive Evaluation** - Accuracy, F1-Score, confusion matrices
✅ **Automated Report Generation** - Professional PDF report with visualizations

## 📁 Project Structure

```
ZEvent/
├── dataset_generator.py      # Creates synthetic event dataset
├── event_classifier.py        # ML pipeline and model training
├── report_generator.py        # Generates PDF report
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
│
├── event_dataset.csv          # Generated dataset (after running)
├── model_results.txt          # Model evaluation results (after running)
├── confusion_matrices.png     # Visualization (after running)
├── model_comparison.png       # Visualization (after running)
└── Event_Classification_Model_Report.pdf  # Final report (after running)
```

## 🚀 Installation & Setup

### Step 1: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 2: Download NLTK Data

The script will automatically download required NLTK data on first run. If you encounter issues, run:

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

## 💻 Usage

### Complete Pipeline (Recommended)

Run all steps sequentially:

```powershell
# Step 1: Generate dataset
python dataset_generator.py

# Step 2: Train models and evaluate
python event_classifier.py

# Step 3: Generate PDF report
python report_generator.py
```

### Individual Steps

**Generate Dataset Only:**
```powershell
python dataset_generator.py
```
Output: `event_dataset.csv`

**Train and Evaluate Models:**
```powershell
python event_classifier.py
```
Outputs:
- `model_results.txt` - Detailed metrics
- `confusion_matrices.png` - Visual confusion matrices
- `model_comparison.png` - Model performance comparison
- `*.pkl` files - Saved models and vectorizer

**Generate Report:**
```powershell
python report_generator.py
```
Output: `Event_Classification_Model_Report.pdf`

## 📊 Dataset Details

- **Total Samples:** 250
- **Categories:** 4 (Technical, Cultural, Sports, Devotional)
- **Distribution:** Balanced (62-63 samples per category)
- **Fields:**
  - `title` - Event name
  - `description` - Detailed event description
  - `category` - Target class label

## 🔬 NLP Preprocessing Pipeline

1. **Text Combination** - Merge title and description
2. **Lowercase Conversion** - Normalize text case
3. **Special Character Removal** - Clean punctuation and digits
4. **Tokenization** - Split into words
5. **Stopword Removal** - Remove common words
6. **Lemmatization** - Reduce to base form
7. **TF-IDF Vectorization** - Convert to numerical features

## 🤖 Models Implemented

### 1. Logistic Regression
- Multi-class classification
- L-BFGS solver
- Fast training and inference

### 2. Support Vector Machine (SVM)
- Linear kernel
- Maximum margin classification
- Robust performance

## 📈 Expected Performance

Both models achieve excellent results:
- **Accuracy:** ~94-98%
- **F1-Score:** ~94-98%

Performance is high due to:
- Well-separated categories
- Balanced dataset
- Effective feature engineering

## 📄 Report Contents

The generated PDF report includes:
1. **Dataset Creation** - Methodology and statistics
2. **Preprocessing** - Detailed pipeline description
3. **Model Selection** - Algorithm explanations
4. **Evaluation Results** - Metrics and visualizations
5. **Conclusion** - Insights and future enhancements

## 🛠️ Technologies Used

- **Python 3.x**
- **scikit-learn** - ML models and preprocessing
- **NLTK** - Natural language processing
- **pandas** - Data manipulation
- **matplotlib/seaborn** - Visualization
- **ReportLab** - PDF generation

## 🔍 Model Files

After training, the following models are saved:
- `tfidf_vectorizer.pkl` - TF-IDF vectorizer
- `logistic_regression.pkl` - Logistic Regression model
- `svm.pkl` - SVM model

Use these for future predictions without retraining.

## 📝 Example Prediction

```python
import joblib

# Load models
vectorizer = joblib.load('tfidf_vectorizer.pkl')
model = joblib.load('logistic_regression.pkl')

# New event
event_text = "AI Workshop Learn about machine learning and build projects"

# Preprocess and predict
processed = preprocess_text(event_text)  # Use preprocessing function
vectorized = vectorizer.transform([processed])
prediction = model.predict(vectorized)

print(f"Category: {prediction[0]}")  # Output: Technical
```

## 📊 Evaluation Metrics

### Accuracy
Measures overall correctness:
```
Accuracy = (Correct Predictions) / (Total Predictions)
```

### F1-Score (Weighted)
Harmonic mean of precision and recall:
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

Weighted average accounts for class distribution.

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Synthetic data generation techniques
- ✅ NLP preprocessing best practices
- ✅ Multi-class text classification
- ✅ Model evaluation and comparison
- ✅ Professional report generation
- ✅ End-to-end ML pipeline development

## 🚀 Future Enhancements

1. **BERT Implementation** - Transformer-based model for better context understanding
2. **Real-world Data** - Replace synthetic data with actual event listings
3. **API Deployment** - REST API for real-time classification
4. **Web Interface** - User-friendly UI for event classification
5. **Multi-label Classification** - Events with multiple categories
6. **Active Learning** - Continuous model improvement

## 🐛 Troubleshooting

**Issue: NLTK download errors**
```python
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import nltk
nltk.download('punkt')
```

**Issue: Memory errors**
- Reduce `max_features` in TfidfVectorizer
- Use smaller dataset for testing

**Issue: Report generation fails**
- Ensure `event_dataset.csv` and `model_results.txt` exist
- Check visualization files are created

## 📧 Contact

For questions or issues, please refer to the code comments or documentation.

---

**Note:** This is a demonstration project for the AI/ML Developer Skill Test. The synthetic dataset is for educational purposes.

## ✅ Checklist

- [x] Synthetic dataset with 200+ samples
- [x] NLP preprocessing pipeline
- [x] Train-test split
- [x] Logistic Regression implementation
- [x] SVM implementation
- [x] Accuracy and F1-score evaluation
- [x] Model report PDF with all requirements

**Status:** ✅ All requirements completed!
