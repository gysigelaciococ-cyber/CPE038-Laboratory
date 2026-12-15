# Lab 4: Recursion

## Factorial trace

| Call | Waits for | Returns |
|---|---|---:|
| `factorial(4)` | `4 * factorial(3)` | 24 |
| `factorial(3)` | `3 * factorial(2)` | 6 |
| `factorial(2)` | `2 * factorial(1)` | 2 |
| `factorial(1)` | Nothing; base case (`n == 1`) | 1 |

## Binary search traces

The data is `[3, 8, 15, 21, 34, 42, 57, 63]`.

| Search for | Calls `(low, high, mid)` | Result |
|---|---|---|
| 34 | `(0, 7, 3)`, `(4, 7, 5)`, `(4, 4, 4)` | Found at index 4 |
| 40 | `(0, 7, 3)`, `(4, 7, 5)`, `(4, 4, 4)`, `(5, 4, None)` | `-1` (not found) |

## Base cases and recursive cases

### `factorial(n)`
- **Base case:** If `n == 1`, return `1`.
- **Recursive case:** Return `n * factorial(n - 1)`.

### `count_items(menu)`
- **Base case:** A non-list item counts as 1. An empty list adds nothing.
- **Recursive case:** If an item is a list (a sub-menu), add the result of `count_items()` for that sub-menu to the total.

### `depth(menu)`
- **Base case:** A menu with no sub-menu inside has depth 1.
- **Recursive case:** For each sub-menu, calculate `1 + depth(sub_menu)` and keep the largest value.

### `binary_search(data, target, low, high)`
- **Base cases:** If `low > high`, return `-1`. If the middle item equals the target, return its index.
- **Recursive case:** If the target is smaller than the middle item, search the left half. Otherwise, search the right half.

## Program results

```text
factorial(4) = 24
factorial(3) = 6
count_items = 8
depth = 3
Search 34
low=0, high=7, mid=3
low=4, high=7, mid=5
low=4, high=4, mid=4
result = 4
Search 40
low=0, high=7, mid=3
low=4, high=7, mid=5
low=4, high=4, mid=4
low=5, high=4, mid=None
result = -1
```

## Analysis questions

1. **What happens if a recursive function has no base case?**  
   The function keeps calling itself and never stops. Python eventually stops the program with a `RecursionError` because the calls use up the available recursion limit.

2. **How many calls did binary search make for 34? For 40? Why is this faster than checking every item on large sorted data?**  
   Searching for 34 took 3 calls. Searching for 40 took 4 calls, including the final call where `low` (5) was greater than `high` (4), so it returned `-1`. It is faster because each call cuts the remaining search range in half instead of checking items one by one.

3. **Give one example of recursive data in a web system other than a menu.**  
   A comment section with replies is one example. A comment can have replies, and each reply can have its own replies, creating a nested structure.

4. **Which part of your beneficiary profile is still unclear, and how will you find out?**  
   I still need to confirm the exact container deposit rules and how the owner wants deposit balances to be recorded. I will clarify this with the owner and compare the answers with the station's current recording process.

## Reflection

1. **Which function was hardest to get right, and what was the bug?**  
   The hardest was `depth(menu)`. My first version returned 1 every time because I forgot to add 1 when going into a sub-menu. I fixed it by tracing the menu by hand and changing the recursive case to `1 + depth(item)`, then taking the maximum. After that, it returned 3, which matched my hand count.

2. **What do you expect to learn from your beneficiary next week?**  
   I expect to learn more about how the station records orders and payments and how it tracks containers issued and returned. I also want to confirm which tasks the owner and staff need the system to make easier. I hope to identify the most important features and confirm how often we can meet or communicate for project updates.

## Reference

Downey, A. B. (2024). *Think Python* (3rd ed.). O'Reilly Media. https://allendowney.github.io/ThinkPython/
