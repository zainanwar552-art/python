#Import nessery modules
from abc import ABC, abstractmethod

class AbstractClass(ABC):

    #function to print a Value
    def print(self,x):
        print("Passed value: ",x)

# abstract method
    @abstractmethod
    def task(self):
        pass

# create sub class
class test_class(AbstractClass):
    def task(self):
        print("we are inside test_class's task")


#create sub class
class test_class(AbstractClass):
    def task(self):
        print("we are inside test_class's task")
        

# object of the test cerated
test_obj = test_class()
test_obj.task()
test_obj.print(100)
