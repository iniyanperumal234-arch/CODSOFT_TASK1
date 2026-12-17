# Movie Genre Classification

A machine-learning project that predicts a movie's genre from its title and plot description using **TF-IDF** feature extraction and **Logistic Regression**.

## Project contents

```text
01_Movie_Genre_Classification/
├── data/
│   ├── description.txt
│   ├── train_data.txt
│   ├── test_data.txt
│   └── test_data_solution.txt
├── train.py
├── requirements.txt
├── movie_genre_predictions.csv
└── README.md
```

The dataset files and a previously generated prediction CSV are included in this ZIP.

## Requirements

- Python 3.9 or newer
- pip

## Installation

Open a terminal in this project folder and run:

```bash
python -m pip install -r requirements.txt
```

## Run the project

```bash
python train.py
```

The script will:

1. Read the training and test datasets from `data/`.
2. Combine each movie title and description into text input.
3. Split the labeled training data into training and validation sets.
4. Convert text into TF-IDF features.
5. Train a Logistic Regression classifier.
6. Print validation accuracy and a classification report.
7. Retrain the model using all labeled training records.
8. Predict genres for the test records and save `movie_genre_predictions.csv`.
9. If `test_data_solution.txt` is present, compare predictions with its labels and print test-set metrics.

## Output

`movie_genre_predictions.csv` contains two columns:

- `ID` — movie record ID
- `Predicted_Genre` — genre predicted by the model

The included CSV contains 54,200 predictions from a previous run. Running `train.py` regenerates this file.

## Algorithms and libraries

- **TF-IDF Vectorizer:** converts movie titles and descriptions into numerical text features.
- **Logistic Regression:** learns to classify the text features into movie genres.
- **pandas:** reads and writes dataset files and prediction results.
- **scikit-learn:** provides text vectorization, model training, data splitting, and evaluation.

## Dataset format

The text files use `:::` as the field separator. Training and solution rows contain ID, title, genre, and description. Test rows contain ID, title, and description.
