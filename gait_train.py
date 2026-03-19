import os
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
import pickle

dataset_path = "gait_dataset"

X = []
y = []

for file in os.listdir(dataset_path):
    if file.endswith(".csv"):
        name = file.split(".")[0]
        df = pd.read_csv(os.path.join(dataset_path, file))

        # Take average values (simple gait feature)
        features = df.mean().values

        X.append(features)
        y.append(name)

# Train KNN model
model = KNeighborsClassifier(n_neighbors=1)
model.fit(X, y)

# Save model
with open("gait_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Gait model trained successfully!")