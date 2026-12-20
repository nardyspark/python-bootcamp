# TODO: Rename the class, its attributes, and its methods so they say what they do
# TODO: Format the code the PEP 8 way: spaces, blank lines, one statement per line
# TODO: Add a class docstring and type hints to every method
# Keep the behavior: the last line must still print "Mouse: 23 left"


class P:
    def __init__(self,n,q):
        self.n=n
        self.q=q

    def a(self,x): self.q+=x

    def r(self,x):
        if x>self.q:
            raise ValueError("not enough")
        self.q-=x

    def d(self):
        return self.n+": "+str(self.q)+" left"

p=P("Mouse",25)
p.a(3)
p.r(5)

print(p.d())
