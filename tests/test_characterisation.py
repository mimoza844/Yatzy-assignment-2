"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_pairs_use_lowest_pair(play):
    screen = play([2, 6, 2, 4, 6], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "4" # The game chooses lower pair instead of higher


def test_bonus_at_exactly_63_points(play):
    dice = (
        [1, 1, 1, 2, 3] + # Ones: 3 points
        [2, 2, 2, 1, 3] + # Twos: 6 points
        [3, 3, 3, 1, 2] + # Threes: 9 points
        [4, 4, 4, 1, 2] + # Fours: 12 points
        [5, 5, 5, 1, 2] + # Fives: 15 points
        [6, 6, 6, 1, 2]   # Sixes: 18 points
    )

    actions = (
        roll() + choose("Ones") +
        roll() + choose("Twos") +
        roll() + choose("Threes") +
        roll() + choose("Fours") +
        roll() + choose("Fives") +
        roll() + choose("Sixes")
    )

    screen = play(dice, actions)

    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == "" # No bonus awarded at 63 points
    assert screen.scores["Total"] == "63"

def test_large_straight(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "20"

def test_not_a_large_straight(play):
    screen = play([1, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "0"

def test_small_straight(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "15"

def test_not_a_small_straight(play):
    screen = play([1, 2, 3, 5, 6], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "0"

def test_full_house(play):
    screen = play([4, 4, 4, 5, 5], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "22"

def test_not_full_house(play):
    screen = play([4, 4, 4, 5, 6], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "0"

def test_five_of_a_kind_is_not_full_house(play):
    screen = play([3, 3, 3, 3, 3], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "15" #Changed it from 0 to 15 since it failed, meaning there is a bug

def test_chance(play):
    screen = play([1, 4, 3, 5, 2], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"

def test_yatzy(play):
    screen = play([4, 4, 4, 4, 4], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"

def test_not_yatzy(play):
    screen = play([4, 4, 3, 4, 4], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "0"
