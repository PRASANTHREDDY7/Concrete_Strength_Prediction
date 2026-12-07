# 🏗️ Concrete Strength Prediction

Predicts the **compressive strength (MPa)** of concrete from its mix (cement, water, slag, ash, additives, aggregates) and age, and serves the model in a **Streamlit app**.

Testing concrete strength in a lab takes up to 28 days. A model that estimates it from the mix helps engineers try recipes before pouring.

## 📊 Data

- **1,030 concrete samples**, 8 inputs + strength (`concrete.csv`)
- Inputs (kg/m³): cement, blast furnace slag, fly ash, water, superplasticizer, coarse aggregate, fine aggregate, plus age (days)
- No missing values; **25 duplicate rows removed** → 1,005 samples

## 🧹 Preparation

- **Age log-transformed** (`log1p`): strength grows fast in the first days and slowly later, so the log makes the relationship closer to linear
- Outliers checked with the IQR rule (few, kept because they are realistic mixes)
- Correlation heatmap and pair plots to understand each ingredient

## 🔍 Findings from EDA

- More **cement** → higher strength (strongest positive driver)
- More **water** → lower strength
- **Superplasticizer** → higher strength (it lets you use less water)
- Age matters a lot: older concrete is stronger

## 🏆 Model

Tried Linear, Ridge and Lasso regression. Final model is a **pipeline**:

```
PolynomialFeatures (degree 2) → StandardScaler → LassoCV
```

- Degree-2 features (8 → 44) capture **interactions** between ingredients, e.g. the cement-to-water balance
- Lasso removes the polynomial features that do not help, which keeps the model from overfitting

| Metric | Result |
|---|---|
| Train R² | 0.878 |
| **Test R²** | **0.873** |
| MAE | 4.40 MPa |
| RMSE | 6.14 MPa |

Train and test R² are almost equal, so the model generalizes well.

## 🖥️ App

`app.py`: enter the mix and age and get the predicted strength. The app applies the same `log1p` to age that the model was trained with.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🧰 Tech stack

Python · pandas · scikit-learn · Streamlit · matplotlib · seaborn
