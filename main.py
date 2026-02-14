import random

class Student:
    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.progress = 0
        self.money = 100
        self.alive = True

    def to_study(self):
        print("Час вчитися")
        self.progress += 0.12
        self.gladness -= 3
        self.money -= 5

    def to_sleep(self):
        print("Я буду спати")
        self.gladness += 3
        self.money -= 2

    def to_chill(self):
        print("Відпочинок")
        self.gladness += 5
        self.progress -= 0.05
        self.money -= 10

    def to_work(self):
        print("Час роботи")
        self.money += 40
        self.gladness -= 4
        self.progress -= 0.03

    def end_of_day(self):
        print(f"Gladness = {self.gladness}")
        print(f"Progress = {round(self.progress, 2)}")
        print(f"Money = {self.money}")

    def live(self, day):
        print(f"{day + 1} of {self.name}'s life")


        if self.money < 20:
            self.to_work()
        else:
            random.choice([self.to_study, self.to_sleep, self.to_chill, self.to_work])()

        self.end_of_day()


Oleksandr = Student("Oleksandr")
print("Student created:", Oleksandr.name)

for day in range(365):
    Oleksandr.live(day)







