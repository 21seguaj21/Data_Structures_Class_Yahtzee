#Main Yahtzee game controller with mid-game Save and Load capability using pickle.#

import os
import pickle
from die import Die
from scorecard import ScoreCard


class YahtzeeGame:
    #Control the flow of a single-player text-based Yahtzee game.#

    SAVE_FILE = "yahtzee_save.pkl"

    def __init__(self):
        self.dice = [Die() for _ in range(5)]
        self.scorecard = ScoreCard()
        self.current_turn = 1

    def roll_all_dice(self):
        #Roll all five dice.#
        for die in self.dice:
            die.roll()

    def display_dice(self):
        #Display the five dice with positions numbered 1 through 5.#
        for i, die in enumerate(self.dice, start=1):
            print(f"{i}: [{die.get_value()}]")

    def save_midgame(self):
        #Serialize and save current game state using pickle.#
        save_data = {
            "current_turn": self.current_turn,
            "scorecard": self.scorecard,
            "dice": self.dice
        }
        with open(self.SAVE_FILE, "wb") as file:
            pickle.dump(save_data, file)
        print(f"\n[Game saved successfully to '{self.SAVE_FILE}']")

    def load_midgame(self):
        #Deserialize turn, scorecard, and dice state from pickle file.#
        if not os.path.exists(self.SAVE_FILE):
            return False

        with open(self.SAVE_FILE, "rb") as file:
            save_data = pickle.load(file)

        self.current_turn = save_data["current_turn"]
        self.scorecard = save_data["scorecard"]
        self.dice = save_data["dice"]
        print(f"\n[Resuming game from Turn {self.current_turn}!]")
        return True

    def delete_save_file(self):
        #Delete saved game state once the game completes.#
        if os.path.exists(self.SAVE_FILE):
            os.remove(self.SAVE_FILE)

    def get_dice_to_keep(self):
        #Ask player which dice to keep, or allow entering 'S' to save and exit.#
        while True:
            try:
                text = input(
                    "Enter dice to KEEP separated by spaces, Enter to keep none, or 'S' to SAVE & QUIT: "
                ).strip()

                if text.upper() in ('S', 'SAVE', 'save', 's', 'Save'):
                    return "SAVE"

                if not text:
                    return []

                keep_positions = [int(val) for val in text.split()]
                if all(1 <= pos <= 5 for pos in keep_positions):
                    return list(set(keep_positions))
                else:
                    raise ValueError

            except ValueError:
                print("Please enter only numbers 1-5 or 'S' to Save.")

    def reroll_dice(self, keep):
        #Reroll every die whose displayed position is not in keep.#
        for i, die in enumerate(self.dice, start=1):
            if i not in keep:
                die.roll()

    def get_dice_values(self):
        #Return the current five die values as a list of integers.#
        return [die.get_value() for die in self.dice]

    def choose_category(self, dice_values):
        #Ask player to choose one available category with point previews.#
        available = self.scorecard.get_available_categories()
        print("\nAvailable Categories & Potential Points:")
        print("-" * 40)

        for idx, category in enumerate(available, start=1):
            potential_score = self.scorecard.calculate_score(category, dice_values)
            print(f"{idx:2d}. {category:16} (+{potential_score} pts)")

        while True:
            try:
                choice = int(input("\nChoose a category number: "))
                if 1 <= choice <= len(available):
                    return available[choice - 1]
                else:
                    print(f"Please enter a number between 1 and {len(available)}.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    def play_turn(self):
        #Play one complete turn. Returns False if player exits to save.#
        print(f"\n--- NEW TURN (Turn {self.current_turn}) ---")
        self.roll_all_dice()
        self.display_dice()

        for roll_num in range(2):
            keep = self.get_dice_to_keep()

            if keep == "SAVE":
                self.save_midgame()
                return False

            if len(keep) == 5:
                break

            self.reroll_dice(keep)
            print(f"\nRoll #{roll_num + 2}:")
            self.display_dice()

        dice_values = self.get_dice_values()
        category = self.choose_category(dice_values)
        points = self.scorecard.calculate_score(category, dice_values)

        self.scorecard.record_score(category, dice_values)
        print(f"\nScored {points} points in '{category}'!")
        return True

    def get_scorecard_filename(self):
        #Ask for a filename and make sure it ends in .txt.#
        filename = input("\nEnter a filename to save your final summary text: ").strip()
        if not filename.endswith(".txt"):
            filename += ".txt"
        return filename

    def play(self):
        #Play a full game or resume a saved game.#
        print("=" * 30)
        print("YAHTZEE")
        print("=" * 30)

        # Check for existing pickle save file
        if os.path.exists(self.SAVE_FILE):
            choice = input("A saved game was found! Resume it? (Y/N): ").strip().upper()
            if choice in ('Y', 'YES', 'y', 'yes', 'Yes'): 
                self.load_midgame()

        # Game loop from current_turn through 13
        while self.current_turn <= 13:
            print(f"\n==================== TURN {self.current_turn} of 13 ====================")
            self.scorecard.display()

            turn_completed = self.play_turn()
            if not turn_completed:
                print("Game saved! Exiting game.")
                return

            self.current_turn += 1

        # End of Game
        print("\n" + "=" * 30)
        print("GAME OVER")
        print("=" * 30)
        print("\nFinal Scorecard:")
        self.scorecard.display()
        print(f"\nTOTAL SCORE: {self.scorecard.total_score()}")

        filename = self.get_scorecard_filename()
        self.scorecard.save_to_file(filename)
        print(f"Scorecard successfully saved to {filename}")

        # Clean up save file upon completing game
        self.delete_save_file()