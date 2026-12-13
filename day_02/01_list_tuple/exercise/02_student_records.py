from enum import nonmember

student_names = ("Juan", "Maria", "Joseph")
student_scores = (100, 90, 10)

for sname, score in zip(student_names,student_scores):
    print (f"your name is: {sname} your score is: {score}")
    highest = None
    if sname > highest:
        highest=score
        sname = sname
    elif score >

