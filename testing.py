import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

df=pd.read_csv("processed_kaggle_data.csv")

# first column = question, last column = difficulty
x=df.iloc[:,0]
y=df.iloc[:,-1]

# clean labels (important)
y=y.astype(str).str.strip()

model=Pipeline([
("tfidf",TfidfVectorizer()),
("clf",LogisticRegression(max_iter=1000))
])

model.fit(x,y)

pickle.dump(model,open("model.pkl","wb"))

print("trained on difficulty column")