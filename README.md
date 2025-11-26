<div align="center">

# 🎯 Event Category Classification

### *AI-Powered Event Intelligence System*

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn"/>
<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
<img src="https://img.shields.io/badge/NLTK-154f3c?style=for-the-badge&logo=python&logoColor=white" alt="NLTK"/>

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![GitHub Stars](https://img.shields.io/github/stars/govindmukhiya23/Event-Category-Classification?style=flat-square)](https://github.com/govindmukhiya23/Event-Category-Classification/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/govindmukhiya23/Event-Category-Classification?style=flat-square)](https://github.com/govindmukhiya23/Event-Category-Classification/network)

**[Features](#-features) • [Installation](#-quick-start) • [Usage](#-usage) • [Models](#-ml-models) • [Results](#-performance-metrics)**

---

</div>

## 🌟 Overview

> **Revolutionizing event categorization through cutting-edge machine learning**

An intelligent classification system that automatically categorizes events into **Technical**, **Cultural**, **Sports**, and **Devotional** categories using advanced NLP techniques and machine learning algorithms.

```ascii
┌─────────────────────────────────────────────────────────────────┐
│  📊 Dataset  →  🔧 NLP Pipeline  →  🤖 ML Models  →  📈 Results │
└─────────────────────────────────────────────────────────────────┘
```

<div align="center">

### 🎯 Achieving 100% Classification Accuracy

</div>

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🔬 **Advanced NLP Pipeline**
- 🧹 Text Cleaning & Normalization
- 🔤 Tokenization with NLTK
- 🎯 Stopword Removal
- 📝 Lemmatization
- 🔢 TF-IDF Vectorization

</td>
<td width="50%">

### 🤖 **Dual ML Models**
- ⚡ Logistic Regression
- 🎯 Support Vector Machine (SVM)
- 📊 100% Accuracy Achieved
- 🏆 Perfect F1-Score
- 💾 Persistent Model Storage

</td>
</tr>
<tr>
<td width="50%">

### 📊 **Comprehensive Analytics**
- 📈 Confusion Matrices
- 📉 Performance Comparisons
- 📋 Classification Reports
- 🎨 Beautiful Visualizations
- 📄 PDF Report Generation

</td>
<td width="50%">

### 🚀 **Production Ready**
- 🔄 Complete Pipeline Automation
- 💡 Demo Prediction Script
- ✅ Verification System
- 📦 Easy Deployment
- 🔐 Robust Error Handling

</td>
</tr>
</table>

---

## 🎨 Architecture

```mermaid
graph LR
    A[📝 Event Data] --> B[🔧 Preprocessing]
    B --> C[🔢 TF-IDF]
    C --> D[🤖 LR Model]
    C --> E[🤖 SVM Model]
    D --> F[📊 Predictions]
    E --> F
    F --> G[✨ Results]
    
    style A fill:#ff6b6b
    style B fill:#4ecdc4
    style C fill:#45b7d1
    style D fill:#96ceb4
    style E fill:#96ceb4
    style F fill:#ffeaa7
    style G fill:#dfe6e9
```

---

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.7+ | pip | git
```

### ⚡ Installation

```bash
# Clone the repository
git clone https://github.com/govindmukhiya23/Event-Category-Classification.git

# Navigate to project directory
cd Event-Category-Classification

# Install dependencies
pip install -r requirements.txt
```

### 🎬 Run Complete Pipeline

```bash
# 1️⃣ Generate synthetic dataset
python dataset_generator.py

# 2️⃣ Train ML models
python event_classifier.py

# 3️⃣ Generate PDF report
python report_generator.py

# 4️⃣ Test predictions (Optional)
python demo_prediction.py

# 5️⃣ Verify installation (Optional)
python verify_project.py
```

---

## 💻 Usage

### 🎯 Quick Prediction

```python
import joblib

# Load trained model
vectorizer = joblib.load('tfidf_vectorizer.pkl')
model = joblib.load('logistic_regression.pkl')

# Classify new event
event = "AI Workshop: Learn Deep Learning and Neural Networks"
prediction = model.predict(vectorizer.transform([event]))

print(f"Category: {prediction[0]}")  # Output: Technical
```

### 🔄 Full Pipeline Example

```python
from event_classifier import EventClassifier

# Initialize classifier
classifier = EventClassifier()

# Prepare data
df = classifier.prepare_data(your_dataframe)

# Train models
classifier.train_models(X_train, y_train)

# Evaluate
results = classifier.evaluate_models(X_test, y_test)
```

---

## 📊 Dataset

<div align="center">

| **Metric** | **Value** |
|:----------:|:---------:|
| 📦 Total Samples | **248** |
| 🎯 Categories | **4** |
| ⚖️ Balance | **Perfect** |
| 📈 Train Split | **80%** |
| 🧪 Test Split | **20%** |

</div>

### 📁 Category Distribution

```
Technical   ████████████████████ 62 samples (25%)
Cultural    ████████████████████ 62 samples (25%)
Sports      ████████████████████ 62 samples (25%)
Devotional  ████████████████████ 62 samples (25%)
```

### 🎭 Categories Overview

<table>
<tr>
<th>🔧 Technical</th>
<th>🎨 Cultural</th>
<th>⚽ Sports</th>
<th>🙏 Devotional</th>
</tr>
<tr>
<td>AI Workshops<br>Hackathons<br>Tech Conferences<br>Coding Bootcamps</td>
<td>Art Exhibitions<br>Music Concerts<br>Dance Performances<br>Cultural Festivals</td>
<td>Tournaments<br>Championships<br>Marathons<br>Fitness Events</td>
<td>Prayer Meetings<br>Meditation Retreats<br>Spiritual Gatherings<br>Religious Ceremonies</td>
</tr>
</table>

---

## 🤖 ML Models

### 1️⃣ Logistic Regression

```python
LogisticRegression(
    max_iter=1000,
    multi_class='multinomial',
    solver='lbfgs',
    random_state=42
)
```

**Strengths:** Fast training • Interpretable • Efficient for text classification

### 2️⃣ Support Vector Machine

```python
SVC(
    kernel='linear',
    probability=True,
    random_state=42
)
```

**Strengths:** Maximum margin • High-dimensional data • Robust performance

---

## 📈 Performance Metrics

<div align="center">

### 🏆 Model Performance

| Model | Accuracy | F1-Score | Precision | Recall |
|:------|:--------:|:--------:|:---------:|:------:|
| **Logistic Regression** | 🎯 **100%** | 🎯 **100%** | 🎯 **100%** | 🎯 **100%** |
| **SVM** | 🎯 **100%** | 🎯 **100%** | 🎯 **100%** | 🎯 **100%** |

</div>

### 📊 Confusion Matrix

```
              Predicted
           Tech  Cult  Sprt  Devt
Actual Tech  ✓     -     -     -
      Cult   -     ✓     -     -
      Sprt   -     -     ✓     -
      Devt   -     -     -     ✓
```

**Perfect Classification Achieved! 🎉**

---

## 🔬 NLP Pipeline

<div align="center">

```mermaid
graph TD
    A[Raw Text] -->|Step 1| B[Lowercase Conversion]
    B -->|Step 2| C[Remove Special Chars]
    C -->|Step 3| D[Tokenization]
    D -->|Step 4| E[Stopword Removal]
    E -->|Step 5| F[Lemmatization]
    F -->|Step 6| G[TF-IDF Vectorization]
    G --> H[Feature Vectors]
    
    style A fill:#ff6b6b
    style B fill:#4ecdc4
    style C fill:#45b7d1
    style D fill:#96ceb4
    style E fill:#ffeaa7
    style F fill:#dfe6e9
    style G fill:#a8e6cf
    style H fill:#ffd3b6
```

</div>

### 🔧 Processing Steps

| Step | Technique | Library | Purpose |
|:----:|:----------|:--------|:--------|
| 1️⃣ | **Text Combination** | Pandas | Merge title + description |
| 2️⃣ | **Normalization** | Python | Lowercase conversion |
| 3️⃣ | **Cleaning** | Regex | Remove special characters |
| 4️⃣ | **Tokenization** | NLTK | Split into words |
| 5️⃣ | **Filtering** | NLTK | Remove stopwords |
| 6️⃣ | **Lemmatization** | NLTK | Word base forms |
| 7️⃣ | **Vectorization** | scikit-learn | TF-IDF features |

---

## 📁 Project Structure

```
Event-Category-Classification/
│
├── 📊 Data & Models
│   ├── event_dataset.csv              # 248 event samples
│   ├── logistic_regression.pkl        # Trained LR model
│   ├── svm.pkl                        # Trained SVM model
│   └── tfidf_vectorizer.pkl          # Feature extractor
│
├── 💻 Source Code
│   ├── dataset_generator.py           # Dataset creation
│   ├── event_classifier.py            # ML pipeline
│   ├── report_generator.py            # PDF generation
│   ├── demo_prediction.py             # Live demo
│   └── verify_project.py              # Verification
│
├── 📈 Results
│   ├── model_results.txt              # Detailed metrics
│   ├── confusion_matrices.png         # Visual matrices
│   └── model_comparison.png           # Performance chart
│
├── 📚 Documentation
│   ├── README.md                      # This file
│   ├── QUICKSTART.md                  # Quick guide
│   ├── SUMMARY.md                     # Project summary
│   └── Event_Classification_Model_Report.pdf
│
└── 📦 Configuration
    └── requirements.txt               # Dependencies
```

---

## 🛠️ Tech Stack

<div align="center">

### Core Technologies

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)

### Machine Learning

[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![NLTK](https://img.shields.io/badge/NLTK-154f3c?style=for-the-badge&logo=python&logoColor=white)](https://www.nltk.org/)

### Visualization

[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge&logo=python&logoColor=white)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-7db0bc?style=for-the-badge&logo=python&logoColor=white)](https://seaborn.pydata.org/)

</div>

---

## 🎯 Key Features Breakdown

### 🔥 What Makes This Special?

<table>
<tr>
<td>

#### 🎨 **Beautiful Visualizations**
- Confusion matrices with heatmaps
- Model comparison bar charts
- Clean, professional designs
- High-resolution exports

</td>
<td>

#### 📄 **Automated Reporting**
- Comprehensive PDF reports
- Dataset statistics
- Model explanations
- Performance metrics

</td>
</tr>
<tr>
<td>

#### 🔄 **End-to-End Pipeline**
- Dataset generation
- Preprocessing automation
- Model training
- Evaluation & reporting

</td>
<td>

#### ✅ **Quality Assurance**
- Verification scripts
- Error handling
- Robust validation
- Reproducible results

</td>
</tr>
</table>

---

## 🚀 Future Enhancements

<div align="center">

| Enhancement | Description | Status |
|:-----------|:-----------|:------:|
| 🤗 **BERT Integration** | Transformer-based classification | 📋 Planned |
| 🌐 **REST API** | Deploy as web service | 📋 Planned |
| 🎨 **Web Interface** | Interactive UI for classification | 📋 Planned |
| 📱 **Mobile App** | iOS/Android application | 💡 Idea |
| 🔄 **Real-time Classification** | Stream processing | 💡 Idea |
| 🌍 **Multi-language Support** | Support for multiple languages | 💡 Idea |

</div>

---

## 📚 Documentation

- 📖 **[Quick Start Guide](QUICKSTART.md)** - Get up and running in 5 minutes
- 📊 **[Project Summary](SUMMARY.md)** - Detailed project overview
- 📄 **[Model Report](Event_Classification_Model_Report.pdf)** - Complete technical report
- 💡 **Code Comments** - Inline documentation throughout

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests
- ⭐ Star this repository

```bash
# Fork the project
# Create your feature branch
git checkout -b feature/AmazingFeature

# Commit your changes
git commit -m 'Add some AmazingFeature'

# Push to the branch
git push origin feature/AmazingFeature

# Open a Pull Request
```

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

<div align="center">

**Govind Mukhiya**

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/govindmukhiya23)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/govindmukhiya23)

</div>

---

## 🙏 Acknowledgments

- **scikit-learn** - For powerful ML algorithms
- **NLTK** - For comprehensive NLP tools
- **Matplotlib & Seaborn** - For beautiful visualizations
- **ReportLab** - For PDF generation capabilities

---

<div align="center">

### 🌟 Star this repository if you found it helpful!

**Made with ❤️ and Python**

[![GitHub Stars](https://img.shields.io/github/stars/govindmukhiya23/Event-Category-Classification?style=social)](https://github.com/govindmukhiya23/Event-Category-Classification/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/govindmukhiya23/Event-Category-Classification?style=social)](https://github.com/govindmukhiya23/Event-Category-Classification/network)
[![GitHub Watchers](https://img.shields.io/github/watchers/govindmukhiya23/Event-Category-Classification?style=social)](https://github.com/govindmukhiya23/Event-Category-Classification/watchers)

---

**© 2025 Event Category Classification. All rights reserved.**

</div>
