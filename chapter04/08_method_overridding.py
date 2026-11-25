class Animal:
    def sound(self):
        print("I am Animal")

class Dog(Animal):
    def sound(self): # overridde Animal.sound
        print("Barks")

# animal_01=Animal()
# animal_01.sound()

# dog_01=Dog()
# dog_01.sound()

# overloading

# class Math:
#     def add(self,*args):
#         sum=0
#         for el in args:
#             sum+=el
#         return sum    
    
# print(Math.add(5,6,6,7,8,89))
