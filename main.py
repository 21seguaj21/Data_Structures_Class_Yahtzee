#Run the text-based Yahtzee game.#

from yahtzee_game import YahtzeeGame


def main():
    #Create and start a Yahtzee game.#
    game = YahtzeeGame()
    game.play()


if __name__ == "__main__":
    main()