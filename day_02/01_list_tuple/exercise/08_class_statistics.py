student_scores = [98, 75, 100, 86, 100, 100]

def ave(x,y):
    aver = x/y
    return aver

length = len(student_scores)
sumsof = sum(student_scores)

aver = ave(sumsof, length)
print(aver)