class Robot:
    
    def __init__(self, name, color, function):
        self.name = name
        self.color = color
        self.function = function
    
    def introduce(self):
        print("Hello! My name is", self.name)
        print("My color is", self.color)
        print("My function is", self.function)

robot1 = Robot("RoboX", "Silver", "Helping humans")

robot1.introduce()