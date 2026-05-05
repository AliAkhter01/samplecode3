import numpy as np
import pandas as pd 
from sklearn.preprocessing import OneHotEncoder,LabelEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import mutual_info_classif
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

df=pd.read_csv("my.csv")

x=df.drop(['price'],axis=1)
y=df['price']

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

num_col=x_train.select_dtypes(include=np.number).columns
cat_col=x_train.select_dtypes(include='object').columns

imp1=SimpleImputer(strategy='mean')
imp2=SimpleImputer(strategy='most_frequent')

x_train[num_col]=imp1.fit_transform(x_train[num_col])
x_test[num_col]=imp1.transform(x_test[num_col])

x_train[cat_col]=imp2.fit_transform(x_train[cat_col])
x_test[cat_col]=imp2.transform(x_test[cat_col])

mi=mutual_info_classif(x_train[num_col],y_train,random_state=42)
mi_series=pd.Series(mi,index=num_col)
selected_num=mi_series[(mi_series>0.1)].index

selected=list(selected_num) + list(cat_col)
x_train=x_train[selected]
x_test=x_test[selected]

cat_col=x_train.select_dftype(include='object').column
ct=ColumnTransformer(
    transformers=[('cat',OneHotEncoder(),cat_col)],
    remainder='passthrough'
    )
    
x_train=ct.fit_transform(x_train)
x_train=ct.transform(x_test)

lt=LabelEncoder()
y_train=lt.fit_transform(y_train)
y_test=lt.transform(y_test)

scale=StandardScaler()
x_train=scale.fit_transform(x_train)
x_test=scale.transform(x_test)


svm=SVC(kernel='rbf',C=1,gamma='scale')
svm.fit(x_train,y_train)
y_pred=svm.predict(x_test)
print("Predicted values from test: ",y_pred)

score=accuracy_score(y_test,y_pred)
print("Accuracy score is: ",score*100)

newData=pd.DataFrame({
    'bedrooms':[100],
    'square footage':[2399],
    'locations':['street no 89'],
    'age':[20],
})

newData=newData[selected]
newData=ct.transform(newData)
newData=scale.transform(newData)
predicted=svm.predict(newData)
print("The predicted price is: ",predicted)








    
    