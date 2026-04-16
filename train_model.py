import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Example data
X = [[1], [2], [3], [4]]
y = [2, 4, 6, 8]

model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))