class dog:
    def speak(self):
        print("barks")
class cat:
    def speak(self):
        print("Meow")

def make_sound(animal):
    animal.speak()

d=dog()
c=cat()
make_sound(d)
make_sound(c)