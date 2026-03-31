import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

data = {
    'Height': [158, 158, 158, 160, 160, 163, 163, 165, 165, 168],
    'Weight': [58, 59, 63, 59, 60, 60, 61, 61, 62, 63],
    'Size': ['M', 'M', 'M', 'M', 'M', 'L', 'L', 'L', 'L', 'L']
}

# convert to DataFrame
df = pd.DataFrame(data)

X=df.iloc[:,:-1]
Y=df.iloc[:,-1]

x_train,x_test,y_train,y_test=train_test_split(X,Y,test_size=0.2,random_state=42)


model=RandomForestClassifier(n_estimators=100)
model.fit(x_train,y_train)

y_pred=model.predict(x_test)
print(f"classification report:{classification_report(y_test,y_pred)}")