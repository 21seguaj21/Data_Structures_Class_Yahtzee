import random


class Die:
    #Represent one six-sided die.#

    def __init__(self):
        #Initialize the die with a value from 1 through 6.#
        self.value = random.randint(1, 6)

    def roll(self):
        #Roll the die and update its value.#
        self.value = random.randint(1, 6)

    def get_value(self):
        #Return the current value of the die.#
        return self.value


roll = Die()
roll.roll()
print(f"Rolled a die: {roll.get_value()}")