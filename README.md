<div align="center">

<img src="assets/banner.png" width="100%" alt="Cognifyz — Machine Learning Internship"/>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

**Machine learning tasks completed during my internship at Cognifyz Technologies, on a real restaurant dataset (Zomato-style: ratings, cuisines, locations, votes).**

</div>

---

## 📈 Results

![Results](assets/results.png)

### Task 1 — Restaurant Ratings Prediction (regression)

| Model | RMSE | R² |
|:---|:---:|:---:|
| Linear Regression | 0.47 | 0.29 |
| Decision Tree | 0.37 | 0.55 |
| **Random Forest** | **0.34** | **0.63** |

Random Forest wins clearly — restaurant ratings depend on non-linear combinations of price, votes and location, which linear regression can't capture.

### Task 3 — Cuisine Classification (9 cuisines)

| Model | Accuracy | F1 |
|:---|:---:|:---:|
| Logistic Regression | 43.5% | 0.30 |
| **Random Forest** | **49.2%** | **0.42** |

Best class: **North Indian (F1 0.65)** — the most common cuisine in the data (599 test samples). Rare cuisines like Chinese (F1 0.07) are hard because the data is heavily imbalanced — an honest limitation, not a modelling failure.

### Task 4 — Location Analysis (exploratory)

- 🗺️ Mapped every restaurant with valid coordinates (latitude/longitude scatter plot)
- 🏙️ Ranked cities by restaurant count and by average rating (minimum 20 restaurants per city, so tiny samples don't skew the ranking)
- 🍜 Found the most common primary cuisine in each of the top 5 cities

## 📊 Dataset

- `Dataset.csv` — the restaurant data used across all three tasks.
- Real Zomato-style data: ratings, cuisines, locations and votes.

## 📁 Tasks

| Notebook | What it does |
|:---|:---|
| `Task_1_Restaurant_Ratings.ipynb` | Predicts aggregate ratings — Linear Regression vs Decision Tree vs Random Forest |
| `Task_3_Cuisine_Classification.ipynb` | Classifies a restaurant's primary cuisine — Logistic Regression vs Random Forest |
| `Task_4_Location_Analysis.ipynb` | Geographic analysis — city rankings, rating maps, cuisine by city |
| `Dataset.csv` | Restaurant data used across all tasks |

## 🛠️ Tech Stack

Python · pandas · scikit-learn · matplotlib · Jupyter Notebook

## 🚀 Run it

```
git clone https://github.com/xi3ju/Cognifyz-ML-Internship.git
cd Cognifyz-ML-Internship
pip install pandas scikit-learn matplotlib jupyter
jupyter notebook
```

Then open any `Task_*.ipynb` and run all cells.

---

## 👩‍💻 Author

**Viju B** — B.E. CSE, Sathyabama Institute of Science and Technology · [GitHub](https://github.com/xi3ju) · [LinkedIn](https://www.linkedin.com/in/viju-b-4499823b4)


## What each task does

- **Task 1 — Restaurant Ratings Prediction (`Task_1_Restaurant_Ratings.ipynb`):** a regression task. It predicts a restaurant's aggregate rating and compares Linear Regression, Decision Tree and Random Forest. Random Forest performs best, with R² 0.63.
- **Task 3 — Cuisine Classification (`Task_3_Cuisine_Classification.ipynb`):** a classification task. It predicts a restaurant's primary cuisine from its features, comparing Logistic Regression and Random Forest across 9 cuisines. Random Forest performs best, at 49.2% accuracy.
- **Task 4 — Location Analysis (`Task_4_Location_Analysis.ipynb`):** an exploratory analysis, not a predictive model. It maps restaurants by latitude and longitude, ranks cities by restaurant count and by average rating, and finds the most common primary cuisine in each of the top 5 cities.

All three tasks use the same `Dataset.csv`.


## How to run Task 1

Task 1 predicts restaurant ratings. It uses `Dataset.csv` in the same folder as the notebook, so no extra download is needed.

```
git clone https://github.com/xi3ju/Cognifyz-ML-Internship.git
cd Cognifyz-ML-Internship
pip install pandas scikit-learn matplotlib jupyter
jupyter notebook
```

Then open `Task_1_Restaurant_Ratings.ipynb` and run all cells, in order. The notebook trains Linear Regression, Decision Tree and Random Forest and compares them on RMSE and R² — Random Forest is the best of the three, with R² 0.63.


## How to run Task 3

Task 3 classifies a restaurant's primary cuisine. It uses the same `Dataset.csv` and the same setup as Task 1 — clone the repo, install the packages and start Jupyter as described in "How to run Task 1" above.

Then open `Task_3_Cuisine_Classification.ipynb` and run all cells, in order. The notebook trains Logistic Regression and Random Forest to predict the primary cuisine across 9 cuisines and compares them on accuracy and F1 — Random Forest is the best of the two, at 49.2% accuracy. North Indian is the best-predicted class (F1 0.65), and it is also the most common cuisine in the data.


## How to run Task 4

Task 4 is an exploratory location analysis — there is no model to train. It uses the same `Dataset.csv` and the same setup as Task 1 — clone the repo, install the packages and start Jupyter as described in "How to run Task 1" above.

Then open `Task_4_Location_Analysis.ipynb` and run all cells, in order. The notebook maps restaurants by latitude and longitude, ranks cities by restaurant count and by average rating (only cities with at least 20 restaurants are ranked, so tiny samples do not top the list), and finds the most common primary cuisine in each of the top 5 cities.


## What the outputs look like

Running a notebook shows its results inline, in the notebook itself:

- **Task 1:** a model-comparison table with RMSE and R² for Linear Regression, Decision Tree and Random Forest. Random Forest comes out on top, with RMSE 0.34 and R² 0.63.
- **Task 3:** a model-comparison table with accuracy and F1 for Logistic Regression and Random Forest (Random Forest: 49.2% accuracy, F1 0.42), plus per-cuisine scores — North Indian is the best-predicted cuisine (F1 0.65), while rare cuisines such as Chinese (F1 0.07) are much harder.
- **Task 4:** a latitude/longitude scatter plot mapping every restaurant with valid coordinates, city rankings by restaurant count and by average rating, and the most common primary cuisine in each of the top 5 cities.

The headline numbers from all three tasks are also summarised in the Results section at the top of this README.
