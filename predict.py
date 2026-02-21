import pickle

model=pickle.load(open("model.pkl","rb"))

qs=[
"Define photosynthesis",
"Explain Newton's laws of motion",
"Analyze quicksort complexity",
"Compare DBMS and RDBMS",
"Design an algorithm for shortest path"
]

for q in qs:
    pred=model.predict([q])[0]
    prob=max(model.predict_proba([q])[0])

    print("\nquestion:",q)
    print("difficulty:",pred)
    print("confidence:",round(prob,3))