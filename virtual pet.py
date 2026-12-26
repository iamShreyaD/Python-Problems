
class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5
        self.energy = 5

    def feed(self):
        # stop from going to 0
        self.hunger = max(0, self.hunger - 2)


    def play(self):
        self.hunger += 1
        # stop from going to 0
        self.energy = max(0, self.energy - 2)

    def status(self):
        print(f"{self.name} | Hunger: {self.hunger} | Energy: {self.energy}")

    def __str__(self):
        print({self.name})

def main():
    pet_name = input("Pet name: ").strip().lower()
    ob1 = Pet(pet_name)

    print("1) Feed  2) Play  3) Status  4) Quit")
    while True:
        
        # check if int and bigger than 0
        choice = input("Choice: ")
        if choice.isdigit() and int(choice) > 0:
            choice = int(choice)
            if choice == 1:
                ob1.feed()
                if ob1.hunger >= 8:
                    print(f"{ob1.name} is very hungry!")
                elif ob1.energy == 0:
                    print(f"{ob1.name} is too tired!")
            elif choice == 2:
                ob1.play()
            elif choice == 3:
                ob1.status()
            elif choice == 4:
                break

main()

        
            

