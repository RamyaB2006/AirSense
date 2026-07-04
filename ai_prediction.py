import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Sample sensor data

data = {
    "mq135":[220,340,410,180],
    "temperature":[29,35,33,27],
    "humidity":[60,55,42,70],
    "uv":[3,8,6,2],
    "air_quality":[0,1,1,0]
}

df = pd.DataFrame(data)

X = df.drop("air_quality",axis=1)
y = df["air_quality"]

model = RandomForestClassifier()

model.fit(X,y)

sample = [[300,31,58,7]]

prediction = model.predict(sample)

print("Prediction:",prediction)