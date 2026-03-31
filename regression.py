import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score

# load dataset
df = pd.read_csv(r'archive\test.csv')

# convert categorical to numeric
df = pd.get_dummies(df)

# handle missing values
df = df.fillna(0)

# split data
X = df.iloc[:, :-1]
Y = df.iloc[:, -1]

x_test,x_train,y_test,y_train=train_test_split(X,Y,test_size=0.2,random_state=42)

# train model
model = LinearRegression()
model.fit(x_train,y_train)

# prediction

y_pred= model.predict(x_test)

print(f"mean squared error={mean_squared_error(y_test,y_pred)}\n r2 score={r2_score(y_test,y_pred)}")