class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age 
        print(f"{self.name} is created")

    def eat(self):
        print(f"{self.name} is eating")
    
    def sleep(self):
        print(f"{self.name} is sleeping")
    
    def make_sound(self):
        print(f"{self.name} makes a sound")
        
        
class Dog(Animal):
    
    def __init__(self, name , age , breed):
        super().__init__(name, age)
        self.breed = breed
        
        
    def make_sound(self):
        print(f'{self.name} says: Ghew Ghew!!')
    
    
    def fetch(self):
        print(f'{self.name} is fetching the ball.')
        

class Cat(Animal):
    
    def __init__(self, name , age , color):
        super().__init__(name, age)
        self.color = color
        
        
    def make_sound(self):
        print(f'{self.name} says: Meow Meow!!')
    
    
    def climb(self):
        print(f'{self.name} is climbing the tree.')   
 
print("\n1. Creating Animal")
        
my_dog = Dog("Sultan", 3, "Bangali Shephard")
my_cat = Cat("Shonali", 2, "Golden")
        
print("\n2. Using Inherited methods")
my_dog.eat()
my_cat.sleep()

print(("\n3. Overridden methods"))

my_dog.make_sound()
my_cat.make_sound()

print('\n4 Child-Specific Methods')

my_dog.fetch()
my_cat.climb()
