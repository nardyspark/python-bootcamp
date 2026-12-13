from enum import nonmember

student_names = ("Juan", "Maria", "Joseph")
student_scores = (100, 90, 11000)

for sname, score in zip(student_names,student_scores):
    print (f"your name is: {sname} your score is: {score}")
max_score = max()
