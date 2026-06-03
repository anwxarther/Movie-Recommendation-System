# 🎬 Movie Recommendation System

A Machine Learning-powered **Content-Based Movie Recommendation System** built with **Python** and **Streamlit**. The application recommends similar movies based on metadata such as genres, cast, crew, keywords, and movie overviews.

---

## 📌 Overview

Finding movies to watch can be overwhelming with thousands of options available. This project uses a **Content-Based Filtering** approach to suggest movies that are similar to a user's selected movie.

The recommendation engine analyzes movie attributes and calculates similarity scores using **Natural Language Processing (NLP)** techniques and **Cosine Similarity**.

---

## ✨ Features

* Recommend movies based on content similarity
* Machine Learning-based recommendation engine
* Fast similarity search using precomputed matrices
* Interactive Streamlit web interface
* Data preprocessing and feature engineering pipeline
* Organized project structure for easy maintenance
* Movie posters using TMDB API

---

## 🛠️ Technologies Used

| Technology   | Purpose                              |
| ------------ | ------------------------------------ |
| Python       | Core programming language            |
| Pandas       | Data manipulation                    |
| NumPy        | Numerical computations               |
| Scikit-Learn | Machine Learning & Cosine Similarity |
| NLTK         | Text preprocessing                   |
| Streamlit    | Web application framework            |
| Pickle       | Model serialization                  |

---

## 📂 Project Structure

```text
movie-recommendation-system/
│
├── models/
│   ├── movies.pkl
│   └── similarity.pkl
│
├── dataset/              # Dataset files (excluded from repository)
│
├── movie-rec-sys.ipynb             # Data preprocessing & model training
├── app.py                # Streamlit application
├── requirements.txt      # Project dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ How It Works

1. Movie metadata is collected and cleaned.
2. Important features are combined:

   * Genres
   * Keywords
   * Cast
   * Crew
   * Overview
   * Production House
3. Text data is transformed into numerical vectors.
4. Cosine Similarity is computed between movies.
5. The system recommends the most similar movies based on the selected title.

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/movie-recommendation-system.git
cd movie-recommendation-system
```

### Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📥 Model Files

The repository may not include large model files due to GitHub size limitations.

Place the following files inside the **models/** directory:

```text
models/
├── movies.pkl
└── similarity.pkl
```

---

## 📸 Application Preview

```text
Select a Movie
       ↓
Generate Recommendations
       ↓
Top Similar Movies Displayed
```

---
# Movie-Recommendation-System
