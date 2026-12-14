# Movie Genre Classification

## Dataset
Put these four files in the `data/` folder:
- `train_data.txt` — ID ::: TITLE ::: GENRE ::: DESCRIPTION
- `test_data.txt` — ID ::: TITLE ::: DESCRIPTION
- `test_data_solution.txt` — ID ::: TITLE ::: GENRE ::: DESCRIPTION
- `description.txt` — dataset description

The large dataset files are not included in this project ZIP. Copy your downloaded files into `data/`.

## Install and run
```bash
pip install -r requirements.txt
python train.py
```

The script trains TF-IDF + Logistic Regression, reports validation metrics, predicts genres for the test file, and saves `movie_genre_predictions.csv`. If `test_data_solution.txt` exists, it also reports test-set metrics.
