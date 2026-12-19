class Counter:
    def __init__(self,count):
        self.count = count

    def add(self):
        self.count+=1
    def sub(self):
        self.count-=1
counter=Counter(1)
counter.add()
counter.add()
counter.add()
print("*"*30)
print("Before Add")
print("*"*30)
print(counter.count)
print("After Subtract")
counter.sub()
print(counter.count)
