# Personal Diary

## 2026-12-09

### What I did

* ***Initial Testing of the Game*** – Since I was the only one familiar with the actual rules of ***Yatzy***, I was responsible for the initial testing of the game to identify any existing bugs.

* ***Secretary*** – This week, I took on the role of secretary for our group and made all the changes to the `REPORT.md` document. However, all group members participated in deciding what content should be added.

* ***Diary*** – I created this diary, which I will continue updating with information from each phase of the group assignment.

This week was mainly focused on group activities. Although we all contributed individually and took on different responsibilities, all group members were actively involved and contributed throughout each part of Phase 1.

### Group decisions and reasons

We devided responsibility for upcoming phases into 3 parts, all 3 parts and its corresponding developer are listed on the top of `REPORT.md`

### Problems encountered

The biggest challenge was understanding what weekly deliverables were expected of us.
There was a lot of information to go through, and in the beginning, it was difficult to know where to actually start.
I'm still not entirely sure whether we have satisfied all the requirements, but we will make sure to ask any questions we might have during the next lecture.

### Commits

We have all made some commits, and everything seems to have been done according to the instructions. However, it feels a bit strange that we are not supposed to use pull requests when pushing new material to ***GitHub***. Pull requests seem like a more sensible way of reviewing and merging new contributions into a shared repository.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## 2026-12-17

### What I did

For ***Phase 2***, it was much easier to describe my individual contributions since the workload was divided equally among the group members.

I wrote tests to verify the scoring of:

* ***Ones***, ***Twos***, ***Threes***, ***Fours***, ***Fives*** and ***Sixes***.
* ***One Pair*** and ***Two Pairs***.
* ***Three of a Kind*** and ***Four of a Kind***.

I also updated `REPORT.md`.

While writing the tests, I discovered another bug. According to traditional Yatzy rules, you should not be able to choose ***Two Pairs*** when you have ***Four of a Kind*** or ***Five of a Kind***.

When choosing ***Two Pairs***, the two pairs must also consist of different numbers. In other words, if I roll two 2s, the second pair must consist of a different number.

### Group decisions and reasons

The division of labor for ***Phase 3*** was already decided last week, and the same decision still stands.

However, we did not divide the ***Phase 2*** tasks entirely accurately, as some ***UI-*** and ***game-related*** tests were still missing. I ended up handling some scoring tests, even though, according to our previous division of labor, I was actually supposed to focus on ***game-related*** testing.

This was definitely a rookie mistake, but as we become more familiar with the code and the tasks at hand, I believe that our individual responsibilities will become increasingly clear and better separated in the future.

### Commits

During ***Phase 2***, I forgot to run `uv run poe check` before committing and pushing my changes to ***GitHub***. As a result, I pushed tests that did not follow the required formatting standards.

There were no major issues, and everything could be resolved without much difficulty. However, it was still a rookie mistake and a bit sloppy on my part. It is something I intend to avoid in future phases by making sure to run the required checks before committing and pushing my changes.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

