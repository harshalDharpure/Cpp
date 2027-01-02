# Competitive Programming in C++ · 1,015 practice problems

Build problem-solving skills for ICPC-style contests and DSA interviews. Start with digits and loops, then work up to graphs, dynamic programming, range queries and contest constructions.

**[Browse all 1,015 problems](Categorised_Problem_Names.md)** · [Seven-day challenge](SEVEN_DAYS.md) · [Practice log](TRACKER.md) · [Follow @harshalDharpure](https://github.com/harshalDharpure)

## Try one before opening the code

For `[4, -6, 3, 5, -2]`, what is the largest sum of a nonempty contiguous slice? Can you solve it in one pass? What if every entry is negative?

<details>
<summary>Check your reasoning</summary>

The answer is **8**, from `[3, 5]`. After reading `4, -6`, the best sum ending there is −2. Extending it with 3 gives 1, so starting over at 3 is better.

| Next number | Best sum ending here | Best seen anywhere |
|---:|---:|---:|
| 4 | 4 | 4 |
| −6 | −2 | 4 |
| 3 | 3 | 4 |
| 5 | 8 | 8 |
| −2 | 6 | 8 |

At each step choose the larger of the new number and the previous ending sum plus that number. Initialize the best result with a real entry. Starting at zero would give an impossible answer for `[-5, -2]`, where the best nonempty sum is −2.

Compare [enumerating every interval](problems/0100.md) with [Kadane’s one-pass solution](problems/0212.md). Then try the [circular version](problems/0211.md).

</details>

## Choose a starting point

| Goal | Start here | Next challenge |
|---|---|---|
| Learn loops and arithmetic | [Sum of digits](problems/0005.md) | [Prime factorization](problems/0035.md) |
| Get comfortable with arrays | [Two sum indices](problems/0076.md) | [Three sum closest](problems/0182.md) |
| Recognize a pattern | [Longest unique substring](problems/0216.md) | [Minimum window substring](problems/0217.md) |
| Reason about greedy choices | [Activity selection](problems/0266.md) | [Deadline scheduling](problems/0968.md) |
| Practice data structures | [Reverse a linked list](problems/0359.md) | [LRU cache](problems/0410.md) |
| Work through graphs | [Breadth-first search](problems/0519.md) | [Dijkstra](problems/0558.md) |
| Design DP states | [Climbing stairs](problems/0616.md) | [0/1 knapsack](problems/0647.md) |
| Prepare for advanced contests | [Fenwick tree](problems/0816.md) | [Heavy-light decomposition](problems/0887.md) |

Each page gives the input, output and an example. Reveal the reasoning first and try writing your own solution. Then open the complete GNU C++17 program, explain why it works and check its running time.

## Run a program

Copy any C++ block into `main.cpp` and compile with modern GNU g++ supporting C++17 and `bits/stdc++.h`. You can also use the included Python 3.9+ helper. It requires no extra Python packages.

```sh
git clone https://github.com/harshalDharpure/competitive-programming-cpp.git
cd competitive-programming-cpp
python practice.py 212
python practice.py 212 --save main.cpp
g++ -std=gnu++17 -O2 main.cpp -o main
```

The first Python command compiles and checks the example. The second writes a new source file without overwriting existing work. Run `./main` on Linux or `.\main.exe` in Windows PowerShell. For custom input directly, use `python practice.py 212 --stdin`.

## Practice together

[Fork the repository](https://github.com/harshalDharpure/competitive-programming-cpp/fork) for your solutions and [practice notes](TRACKER.md). Star the repo to find it again. [Follow Harshal](https://github.com/harshalDharpure) for more projects. A counterexample is a useful contribution. [See how to report one](CONTRIBUTING.md).

### Scope and testing

These exercises use original practice variants based on a list of titles. Check each problem’s limits, indexing, tie rules and output convention before solving. Some advanced exercises use smaller bounds and simpler exact algorithms. For example, [persistent DSU](problems/0898.md) copies each version. [#751](problems/0751.md) uses trial division on classroom integers.

The samples check the published code. They do not establish correctness for every input or acceptance by an external judge. See the [validation notes](VALIDATION.md) for additional checks.
