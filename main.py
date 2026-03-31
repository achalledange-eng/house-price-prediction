import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("data.csv")

X = data[['area', 'bedrooms']]
y = data['price']

model = LinearRegression()
model.fit(X, y)

area = int(input("Enter area: "))
bedrooms = int(input("Enter bedrooms: "))

prediction = model.predict([[area, bedrooms]])

print("Predicted Price:", int(prediction[0]))