

menu = [
    'Home',
    ['Products', ['Laptops', 'Phones'], 'Services'],
    'About',
    ['Help', ['FAQ']]
]

data = [3, 8, 15, 21, 34, 42, 57, 63]


def factorial(n):
    """Return the factorial of n using recursion."""
    if n == 1:
        return 1
    return n * factorial(n - 1)


def count_items(menu):
    """Count all items in a menu, including items in sub-menus."""
    total = 0
    for item in menu:
        if isinstance(item, list):
            total += count_items(item)
        else:
            total += 1
    return total


def depth(menu):
    """Return the deepest menu level, with the top level as 1."""
    deepest = 1
    for item in menu:
        if isinstance(item, list):
            deepest = max(deepest, 1 + depth(item))
    return deepest


def binary_search(data, target, low, high):
    """Find target in sorted data using recursive binary search."""
    if low > high:
        print(f"low={low}, high={high}, mid=None")
        return -1

    mid = (low + high) // 2
    print(f"low={low}, high={high}, mid={mid}")

    if data[mid] == target:
        return mid
    elif target < data[mid]:
        return binary_search(data, target, low, mid - 1)
    else:
        return binary_search(data, target, mid + 1, high)


if __name__ == "__main__":
    print("factorial(4) =", factorial(4))
    print("factorial(3) =", factorial(3))
    print("count_items =", count_items(menu))
    print("depth =", depth(menu))

    print("Search 34")
    print("result =", binary_search(data, 34, 0, len(data) - 1))

    print("Search 40")
    print("result =", binary_search(data, 40, 0, len(data) - 1))
