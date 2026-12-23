# Personal Diary

## 2026-12-09

### What I did

I created our group's GitHub repository and set up the Yatzy project according to the instructions and gave access to my group memebers and installed the dependencies using `uv sync`.
### Group decisions and reasons

We decided to use a shared repository to work together on this assignment. 

### Problems encountered
No specific problems encountered.
### Commits
No specific problems encountered.

## 2026-12-09- 2026-12-10

### What I did

Reviewed `app.py` and identified mixed responsibilities, code smells and problems with testability. I mentioned that randomly generated dice values make testing difficult. We then discussed how predefined dice values could make testing easier. This would allow us to compare the expected result with the actual result. We later used this approach in our characterisation tests.

### Problems encountered
The mixed responsibilities and randomly generated dice values made the code difficult to test.

### Comites
`5d7120a`- Add personal diary.


### 2026-12-13

### What I did 
Reviewed README.md, helper.py and existing characterisation test to understand how the testing worked. 

I created a separate file,` test_rolling_holding_messages`.py and wrote my six test cases: 

* test_rolling_dice
* test_holding_dice
* test_releasing_dice
* test_scoring_before_rolling
* test_holding_after_last_roll
* test_choosing_same_category_twice 

I used predefined dice values to compare the expected results with the actual results. I wrote and tested one test case at a time to understand how each test worked. All the six test cases passed. 

### Group decisions and reasons

We decided to divide the characterisation test between the three group members to share the workload and become more efficient.
My responsibility was to test rolling, holding, releasing dice and the message when a move was refused. 
I initially started my part in a separate test file to avoid conflicts with the other group members. We scheduled an upcoming group meeting to discuss our progress on December 14 and agreed to not commit nor push our tests before the group meeting. 

### Problems encountered 
During the testing I encountered some problems.
* I typed the wrong folder name when running the tests.
* I made some syntax misstakes in the code. 
* I forgot to save the file before running the tests.
* I gave multiple test functions the same name, causing only one test to run.

I corrected the mistakes and all six tests passed. 

### Commits
No commits were made according to our group agreement.

## 2026-12-14

### What I did

We had our scheduled group meeting and discussed our progress. I moved my six test cases from my separate test file into our shared test file, `test_characterisation.py`.

I then deleted my separate test file.

Together, we reviewed our tests and checked the code coverage.

I ran `uv run poe check` to check that everything worked correctly. All existing test cases passed. I committed and pushed my work to GitHub.

### Group decisions and reasons

We decided to combine our test cases into one shared test file to keep the tests organised.

### Problems encountered

During the quality check, a comment in the code was too long. We corrected it through formatting. After formatting, all checks and existing test cases passed.

### Commits

`0f4df12` - Add six characterisation tests for rolling, holding and refused actions. 

## 2026-12-20

### What I did 
I pulled the latest changes from GitHub to update my local project.
I ran `uv run poe coverage`. All 34 test cases passed and we reached a code coverage of 92 %. According to the assignment instructions, we needed to change a value in the code to check if a test could detect the error. 
I temporarily changed the number of remaining rolls in the action_roll() method in app.py from:

self.r = self.r -1

to:

self.r = self.r -3

I ran `test_holding_dice` and received the result [1,2,3,4,5] when the expected result should have been [1,6,6,6,6]. The test faied as expected, confirming it could detect the error. I restored the original code and ran the test again. The test passed. 
To complete the quality check I ran `uv run poe check`. All 34 test cases passed.
The results and the test verification were documented in REPORT.md under the section "How we worked". I commmitted and pushed the changes to GitHub.

### Group decisions and reasons
We discussed the code coverage and agreed that 92 % was good enough and decided not to increase the coverage further more. 
We also confirmed the division of resposibilities for Task 3: 

* Mimoza- App
* Dominik- Scoring
* Darius - Game
We divided the responsibilities to share the workload between the three group members. 

### Problems encountered
No unexpected problems occurred, the test failure was intentional and part of the assignment requirements. 

### Commits
`d2b6f71`- Updated REPORT.md with task 2 characterisation test results and verification. 