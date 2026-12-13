# tiny-lis-solver

![](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)
![](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/ezradesmonds/tiny-lis-solver/rank.svg)
![](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/ezradesmonds/tiny-lis-solver/reward.svg)

Shortest Python LIS solver for make.fun's "Tiny LIS: Shortest Python Subsequence Solver Wins" bounty ($2). Reads `/input/<id>.in`, writes LIS lengths to `/output/<id>.out`. O(n log n) patience sorting via `bisect`, with the LIS core factored into one shared helper used by both the solver and the self-test. The solver is 348 bytes. Self-test: `python3 main.py --check`.
