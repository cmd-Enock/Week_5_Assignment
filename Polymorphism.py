class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Bike(Vehicle):
    def move(self):
        print("Pedaling on the track 🚴")

# Creating a list of vehicle objects
vehicles = [Car(), Plane(), Bike()]

# Loop through and call move()
for v in vehicles:
    v.move()
