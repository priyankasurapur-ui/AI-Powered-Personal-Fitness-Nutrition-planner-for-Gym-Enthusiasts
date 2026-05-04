import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# Sample dataset (you can replace with Kaggle dataset later)
data = {
    "Age": [20,25,30,35,40,22,28,33,38,45],
    "Height": [160,170,180,175,165,172,178,169,182,168],
    "Weight": [55,65,75,70,68,60,72,66,80,74],
    "Duration": [20,30,40,35,25,30,45,20,50,40],
    "Calories": [150,250,400,350,200,300,450,180,500,420]
}

df = pd.DataFrame(data)

X = df[["Age","Height","Weight","Duration"]]
y = df["Calories"]

model = RandomForestRegressor()
model.fit(X, y)

# Save model
pickle.dump(model, open("calorie_model.pkl", "wb"))

print("✅ Model trained and saved!")

