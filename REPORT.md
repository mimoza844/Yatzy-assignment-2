# Assignment 2: *Group 4*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->


| Member    | Part       |
|-----------|------------|
| *Dominik* | *Scoring*  |
| *Darius*  | *Game*     |
| *Mimoza*  | *App*      |

## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->
***Layers***

Underneath you can find the four different classes and which methods currently handles them.

* Scoring - `calc()`, `action_score()`, `show()`, `old_bonus()`
* Dice - `__init__()`, `new_game()`, `action_roll()`, `action_hold()`, `action_score()`
* Game state - `__init__()`, `new_game()`, `action_roll()`, `action_hold()`, `action_score()`
* User interface - `compose()`, `on_mount()`, `new_game()`, `action_roll()`, `action_hold()`, `action_score()`, `show()`, `on_data_table_row_selected()`

All methods are present in multiple classes except `calc()`

-------------------------------------------------------------------------------------------------------------------------------------------------------

***Smells***

`__init__()`

Has poorly written variable names which affects readability in a negative way and leaves room for confusion, also the same code is repeated when initializing and restarting the game. If the initialization needs to be changed, the changes must be made in multiple places.
`100-105`

`calc()`

A long method with al lot of if statements that affects readability, flexibility and testability, there simply is to much logic in one place.
`177-236`

`app.py`

The entire `app.py` is a God Class because it handles far too much logic and has too many responsibilities. 
`81-348`

`bonus_calculation()`

The bonus calculation is repeated in different parts of the code, the conditions are also inconsistent as some use >63 while others use >=63. This can lead to incorrect results.
`249,325,348`

`new_game()`

Just like in `__init__()` the same code is repeated when initializing and restarting the game. If the initialization needs to be changed, the changes must be made in multiple places.
`137-141`


-------------------------------------------------------------------------------------------------------------------------------------------------------

***What makes it hard to test***

The code does not have a clear separation of responsibilities. Scoring rules, dice, game state and the user interface are tightly connected within the same class, making it hard to test individual parts of the program.

Also, the dice values are randomly generated, making the results unpredictable and difficult to test.

Regarding testing and evaluating whether the program calculates the score correctly, we could use predefined dice values during testing and compare the expected result with the actual result.

---------------------------------------------------------------------------------------------------------------------------------------------------------

***The bugs***

We found one bug while playing the game and another while reviewing the code. The first bug was easy to identify because the game always returned the lowest value of a pair, even though it was supposed to return the highest value when two pairs were present. The second bug was a little more difficult to reproduce while playing the game, as it only occurred when the score was exactly 63. However, we were able to identify it by reviewing the code.

* ***Scoring of One pair***    -   The game always returns the value of the lowest pair when more than ***One pair*** is present.
* ***Scoring of Bonus***       -   The ***Bonus*** is only awarded when total score of Ones-Sixes is more than 63, not when score is exactly 63.
* ***Scoring of Full house***  -   Points should not be awarded for ***Full house*** when ***Five of a kind*** is present.
* ***Scoring of Two pairs***   -   Points should not be awarded for ***Two pairs*** when both pairs consist of the same number, e.g. four 2s.



## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->
***Characterisation tests***

Together, we had 34 test cases and we managed to reach a coverage of 92 %. All test cases passed. As a group, we decided that the achieved coverage was sufficient and agreed not to increase it more.

***Test verification***

The requirement is to change a number in the code, check that the test fails and then restore the original code. 
To put this to the test, we temporarily changed the number of remaining rolls in the action_roll() method from self.r = self.r -1 to self.r = self.r -3

As expected the test_holding_dice test failed. We received the result : [ 1,2, 3,4,5] when we were supposed to receive the result: [ 1,6,6,6,6]. This confirms that the test can detect errors.

After restoring the original code the test passed again. 

***Final quality check***

To finalise the quality checks, we ran **`uv run poe check`**. All our 34 test cases passed.
## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
