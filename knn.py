import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,confusion_matrix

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


model=KNeighborsClassifier(n_neighbors=3)
model.fit(x_train,y_train)

y_pred=model.predict(x_test)
print(f"accuracy score {accuracy_score(y_test,y_pred)*100}%\n confusion matrix={confusion_matrix(y_test,y_pred)}")