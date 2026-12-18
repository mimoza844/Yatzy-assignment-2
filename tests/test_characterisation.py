"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, hold, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_pairs_use_lowest_pair(play):
    screen = play([2, 6, 2, 4, 6], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "4"  # The game chooses lower pair instead of higher


def test_bonus_at_exactly_63_points(play):
    dice = (
        [1, 1, 1, 2, 3]  # Ones: 3 points
        + [2, 2, 2, 1, 3]  # Twos: 6 points
        + [3, 3, 3, 1, 2]  # Threes: 9 points
        + [4, 4, 4, 1, 2]  # Fours: 12 points
        + [5, 5, 5, 1, 2]  # Fives: 15 points
        + [6, 6, 6, 1, 2]  # Sixes: 18 points
    )

    actions = (
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes")
    )

    screen = play(dice, actions)

    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == ""  # No bonus awarded at 63 points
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

    assert (
        screen.scores["Full house"] == "15"
    )  # Changed it from 0 to 15 since it failed, meaning there is a bug


def test_chance(play):
    screen = play([1, 4, 3, 5, 2], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"


def test_yatzy(play):
    screen = play([4, 4, 4, 4, 4], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"


def test_not_yatzy(play):
    screen = play([4, 4, 3, 4, 4], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "0"


# Testing that the correct dice values are displayed.
def test_rolling_dice(play):
    screen = play([1, 2, 3, 4, 5], roll())

    assert screen.dice == [1, 2, 3, 4, 5]


# Testing that a held die keeps its value.
def test_holding_dice(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6, 6], roll() + hold(1) + roll())

    assert screen.dice == [1, 6, 6, 6, 6]
    assert screen.held == [True, False, False, False, False]


# testing if a released die can be rolled again.
def test_releasing_dice(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6, 6, 6], roll() + hold(1) + hold(1) + roll())

    assert screen.dice == [6, 6, 6, 6, 6]
    assert screen.held == [False, False, False, False, False]


# test that scoring before rollingis refused.
def test_scoring_before_rolling(play):
    screen = play([], choose("Chance"))

    assert screen.scores["Chance"] == ""
    assert screen.status == "Roll the dice first."


# testing holding after the last roll is refused.
def test_holding_after_last_roll(play):
    screen = play([1, 2, 3, 4, 5, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6], roll() + roll() + roll() + hold(1))

    assert screen.held == [False, False, False, False, False]
    assert screen.status == "No rolls left: choose a category."


# testing that scoring in the same category twice is refused.
def test_choosing_same_category_twice(play):
    screen = play(
        [1, 2, 3, 4, 5, 6, 6, 6, 6, 6], roll() + choose("Chance") + roll() + choose("Chance")
    )

    assert screen.scores["Chance"] == "15"
    assert screen.status == "Chance is already used. Choose another category."


# Testing One pair--------------------------------------------------------------
def test_one_pair(play):
    screen = play([3, 2, 5, 6, 3], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "6"

    screen = play([3, 2, 5, 5, 3], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "6"

    screen = play([2, 2, 2, 5, 5], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "4"

    screen = play([1, 1, 1, 1, 1], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "2"

    screen = play([5, 2, 5, 5, 5], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "10"


# -------------------------------------------------------------------------------


# Testing Two pair--------------------------------------------------------------
def test_two_pairs(play):
    screen = play([3, 2, 5, 3, 2], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "10"

    screen = play([5, 5, 6, 3, 6], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "22"

    screen = play([6, 6, 6, 6, 6], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "24"

    screen = play([4, 4, 4, 2, 2], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "12"


# -------------------------------------------------------------------------------


# Testing Three of a kind-------------------------------------------------------
def test_three_of_a_kind(play):
    screen = play([3, 3, 3, 4, 2], roll() + choose("Three of a kind"))
    assert screen.scores["Three of a kind"] == "9"

    screen = play([5, 5, 2, 5, 2], roll() + choose("Three of a kind"))
    assert screen.scores["Three of a kind"] == "15"

    screen = play([6, 6, 6, 6, 6], roll() + choose("Three of a kind"))
    assert screen.scores["Three of a kind"] == "18"

    screen = play([5, 5, 5, 1, 5], roll() + choose("Three of a kind"))
    assert screen.scores["Three of a kind"] == "15"


# -------------------------------------------------------------------------------


# Testing Four of a kind--------------------------------------------------------
def test_four_of_a_kind(play):
    screen = play([3, 3, 3, 3, 2], roll() + choose("Four of a kind"))
    assert screen.scores["Four of a kind"] == "12"

    screen = play([2, 3, 2, 2, 2], roll() + choose("Four of a kind"))
    assert screen.scores["Four of a kind"] == "8"

    screen = play([4, 4, 4, 4, 4], roll() + choose("Four of a kind"))
    assert screen.scores["Four of a kind"] == "16"


# -------------------------------------------------------------------------------


# Testing Ones------------------------------------------------------------------
def test_ones(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Ones"))
    assert screen.scores["Ones"] == "1"

    screen = play([1, 1, 3, 3, 5], roll() + choose("Ones"))
    assert screen.scores["Ones"] == "2"

    screen = play([1, 2, 2, 1, 1], roll() + choose("Ones"))
    assert screen.scores["Ones"] == "3"

    screen = play([1, 2, 1, 1, 1], roll() + choose("Ones"))
    assert screen.scores["Ones"] == "4"

    screen = play([1, 1, 1, 1, 1], roll() + choose("Ones"))
    assert screen.scores["Ones"] == "5"


# -------------------------------------------------------------------------------


# Testing Twos------------------------------------------------------------------
def test_twos(play):
    screen = play([2, 1, 3, 4, 5], roll() + choose("Twos"))
    assert screen.scores["Twos"] == "2"

    screen = play([2, 2, 3, 4, 5], roll() + choose("Twos"))
    assert screen.scores["Twos"] == "4"

    screen = play([2, 3, 2, 2, 3], roll() + choose("Twos"))
    assert screen.scores["Twos"] == "6"

    screen = play([2, 2, 4, 2, 2], roll() + choose("Twos"))
    assert screen.scores["Twos"] == "8"

    screen = play([2, 2, 2, 2, 2], roll() + choose("Twos"))
    assert screen.scores["Twos"] == "10"


# -------------------------------------------------------------------------------


# Testing Threes----------------------------------------------------------------
def test_threes(play):
    screen = play([3, 1, 2, 4, 5], roll() + choose("Threes"))
    assert screen.scores["Threes"] == "3"

    screen = play([3, 2, 3, 1, 1], roll() + choose("Threes"))
    assert screen.scores["Threes"] == "6"

    screen = play([3, 3, 2, 3, 2], roll() + choose("Threes"))
    assert screen.scores["Threes"] == "9"

    screen = play([3, 3, 4, 3, 3], roll() + choose("Threes"))
    assert screen.scores["Threes"] == "12"

    screen = play([3, 3, 3, 3, 3], roll() + choose("Threes"))
    assert screen.scores["Threes"] == "15"


# -------------------------------------------------------------------------------


# Testing Fours-----------------------------------------------------------------
def test_fours(play):
    screen = play([4, 1, 2, 5, 5], roll() + choose("Fours"))
    assert screen.scores["Fours"] == "4"

    screen = play([4, 2, 4, 5, 5], roll() + choose("Fours"))
    assert screen.scores["Fours"] == "8"

    screen = play([4, 4, 5, 4, 5], roll() + choose("Fours"))
    assert screen.scores["Fours"] == "12"

    screen = play([4, 4, 4, 5, 4], roll() + choose("Fours"))
    assert screen.scores["Fours"] == "16"

    screen = play([4, 4, 4, 4, 4], roll() + choose("Fours"))
    assert screen.scores["Fours"] == "20"


# -------------------------------------------------------------------------------


# Testing Fives-----------------------------------------------------------------
def test_fives(play):
    screen = play([5, 1, 2, 3, 4], roll() + choose("Fives"))
    assert screen.scores["Fives"] == "5"

    screen = play([5, 1, 5, 2, 2], roll() + choose("Fives"))
    assert screen.scores["Fives"] == "10"

    screen = play([5, 5, 5, 1, 1], roll() + choose("Fives"))
    assert screen.scores["Fives"] == "15"

    screen = play([5, 5, 1, 5, 5], roll() + choose("Fives"))
    assert screen.scores["Fives"] == "20"

    screen = play([5, 5, 5, 5, 5], roll() + choose("Fives"))
    assert screen.scores["Fives"] == "25"


# -------------------------------------------------------------------------------


# Testing Sixes-----------------------------------------------------------------
def test_sixes(play):
    screen = play([6, 1, 2, 3, 4], roll() + choose("Sixes"))
    assert screen.scores["Sixes"] == "6"

    screen = play([6, 6, 2, 3, 2], roll() + choose("Sixes"))
    assert screen.scores["Sixes"] == "12"

    screen = play([6, 6, 2, 6, 2], roll() + choose("Sixes"))
    assert screen.scores["Sixes"] == "18"

    screen = play([6, 6, 1, 6, 6], roll() + choose("Sixes"))
    assert screen.scores["Sixes"] == "24"

    screen = play([6, 6, 6, 6, 6], roll() + choose("Sixes"))
    assert screen.scores["Sixes"] == "30"


# -------------------------------------------------------------------------------


def test_end_screen_low_score(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    dice = [1] * 75
    actions = []

    for category in categories:
        actions += roll() + choose(category)

    screen = play(dice, actions)

    assert screen.final is not None
    assert screen.verdict == "Better luck next time."


def test_end_screen_not_bad(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    dice = [6, 6, 6, 6, 6] * 6 + [6, 6, 6, 6, 6] * 7 + [1, 2, 3, 4, 5] + [1, 2, 3, 4, 5]

    actions = []
    for category in categories:
        actions += roll() + choose(category)

    screen = play(dice, actions)

    assert screen.verdict == "Not bad. The dice were against you."


def test_end_screen_good_game(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]
    dice = [6] * 75
    actions = []

    for category in categories:
        actions += roll() + choose(category)

    screen = play(dice, actions)

    assert screen.final == "218"
    assert screen.verdict == "Good game."


def test_end_screen_very_good(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]
    dice = (
        [1] * 5
        + [2] * 5
        + [3] * 5
        + [4] * 5
        + [5] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [6] * 5
        + [1, 2, 3, 4, 5]
    )
    actions = []

    for category in categories:
        actions += roll() + choose(category)

    screen = play(dice, actions)

    assert screen.final == "293"
    assert screen.verdict == "Very good! The dice liked you."


def test_end_screen_outstanding(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]
    dice = (
        [1] * 5
        + [2] * 5
        + [3] * 5
        + [4] * 5
        + [5] * 5
        + [6] * 5
        + [6, 6, 5, 4, 3]
        + [6, 6, 5, 5, 1]
        + [6, 6, 6, 5, 4]
        + [6, 6, 6, 6, 1]
        + [1, 2, 3, 4, 5]
        + [2, 3, 4, 5, 6]
        + [6, 6, 6, 5, 5]
        + [6, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
    )
    actions = []

    for category in categories:
        actions += roll() + choose(category)

    screen = play(dice, actions)

    assert screen.final == "374"
    assert screen.verdict == "Outstanding! A score for the wall."
