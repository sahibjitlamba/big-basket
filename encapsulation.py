class first:
    def _init_(self,a,b,c):
        self.a=a
        self._b=b
        self._b_c=c
    def check(self):
        print("second",self.a,self._b,self.__c)

class second(first):
    def __init__(self,a,b,c):
        print("first",a,b,c)
        first._init_(self,a,b,c) 

    def again_check(self):
        print("third",self.a)
        print("fourth",self._b)
        print("fifth",self.__c)
ram=second(5,2,3)
ram.check()
ram.again_check()                 
            