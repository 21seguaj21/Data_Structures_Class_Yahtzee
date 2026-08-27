#ScoreCard class for the Yahtzee project.#


class ScoreCard:
    #Store and calculate scores for one Yahtzee game.#

    UPPER_CATEGORIES = ("Ones", "Twos", "Threes", "Fours", "Fives", "Sixes")

    def __init__(self):
        self.scores = {category: None for category in (
            "Ones", "Twos", "Threes", "Fours", "Fives", "Sixes",
            "Three of a Kind", "Four of a Kind", "Full House",
            "Small Straight", "Large Straight", "Yahtzee", "Chance")}

    def upper_section_subtotal(self):
        #Calculate the sum of all filled upper section categories.#
        return sum(
            self.scores[cat] for cat in self.UPPER_CATEGORIES 
            if self.scores[cat] is not None
        )

    def upper_bonus(self):
        #Return 35 if upper subtotal is 63 or higher, otherwise 0.#
        return 35 if self.upper_section_subtotal() >= 63 else 0

    def display(self):
        #Display the current scorecard including bonus info.#
        print("\nScorecard")
        print("-" * 25)
        for category, score in self.scores.items():
            print(f"{category:16}: {score if score is not None else '--'}")
        
        subtotal = self.upper_section_subtotal()
        bonus = self.upper_bonus()
        print("-" * 25)
        print(f"Upper Subtotal   : {subtotal}/63")
        print(f"Upper Bonus      : {bonus}")

    def get_counts(self, values):
        #Return a dictionary counting each die value.#
        counts = {}
        for value in values:
            counts[value] = counts.get(value, 0) + 1
        return counts

    def three_of_a_kind(self, values):
        return sum(values) if max(self.get_counts(values).values(), default=0) >= 3 else 0

    def four_of_a_kind(self, values):
        return sum(values) if max(self.get_counts(values).values(), default=0) >= 4 else 0

    def full_house(self, values):
        return 25 if sorted(self.get_counts(values).values()) == [2, 3] else 0

    def small_straight(self, values):
        dice = set(values)
        straights = ({1, 2, 3, 4}, {2, 3, 4, 5}, {3, 4, 5, 6})
        return 30 if any(straight <= dice for straight in straights) else 0

    def large_straight(self, values):
        dice = set(values)
        return 40 if dice in ({1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}) else 0

    def yahtzee(self, values):
        return 50 if len(values) == 5 and len(set(values)) == 1 else 0

    def calculate_score(self, category, values):
        upper = {"Ones": 1, "Twos": 2, "Threes": 3, "Fours": 4,
                 "Fives": 5, "Sixes": 6}
        if category in upper:
            return sum(value for value in values if value == upper[category])
        methods = {
            "Three of a Kind": self.three_of_a_kind,
            "Four of a Kind": self.four_of_a_kind,
            "Full House": self.full_house,
            "Small Straight": self.small_straight,
            "Large Straight": self.large_straight,
            "Yahtzee": self.yahtzee,
            "Chance": sum,
        }
        if category not in methods:
            raise ValueError(f"Unknown category: {category}")
        return methods[category](values)

    def record_score(self, category, values):
        if category not in self.scores or self.scores[category] is not None:
            return False
        self.scores[category] = self.calculate_score(category, values)
        return True

    def get_available_categories(self):
        return [category for category, score in self.scores.items() if score is None]

    def total_score(self):
        category_total = sum(score for score in self.scores.values() if score is not None)
        return category_total + self.upper_bonus()

    def save_to_file(self, filename):
        with open(filename, "w") as file:
            file.write("Scorecard\n")
            file.write("=" * 25 + "\n")
            for category, score in self.scores.items():
                file.write(f"{category:16}: {score if score is not None else '--'}\n")
            file.write("-" * 25 + "\n")
            file.write(f"Upper Subtotal   : {self.upper_section_subtotal()}\n")
            file.write(f"Upper Bonus      : {self.upper_bonus()}\n")
            file.write(f"Total Score      : {self.total_score()}\n")