# CPE 038 -- Laboratory Activity 2

## Lab 3 Report: Data Structures

### Prediction and Actual Output

  -------------------------------------------------------------------------------------------------
  Task              Prediction        Actual output                               Same? If not,
                                                                                  why?
  ----------------- ----------------- ------------------------------------------- -----------------
  Queue             Served: C1, C2,   Served:                                     Yes. `popleft()`
                    C3. Still         `['C1', 'C2', 'C3']``<br>`{=html}Waiting:   removes from the
                    waiting: C4, C5,  `['C4', 'C5', 'C6']`                        front, so the
                    C6.                                                           first three
                                                                                  customers to
                                                                                  arrive are
                                                                                  served.

  Stack             Remaining         Remaining actions: `['type A', 'type B']`   Yes. `pop()`
                    actions: type A,                                              removes from the
                    type B.                                                       end. The last
                                                                                  three actions
                                                                                  removed are
                                                                                  delete, type C,
                                                                                  and bold.

  Dictionary        coffee 3, tea 2,  coffee 3`<br>`{=html}tea                    Yes. The
                    bread 1.          2`<br>`{=html}bread 1                       dictionary
                                                                                  displays the
                                                                                  items in the
                                                                                  order they first
                                                                                  appeared in the
                                                                                  orders list.

  Set               4 unique          Unique visitors: 4`<br>`{=html}Who:         Yes. The repeated
                    visitors: U1, U2, `['U1', 'U2', 'U3', 'U4']`                  U3 and U1 entries
                    U3, U4.                                                       are removed, and
                                                                                  `sorted()`
                                                                                  arranges the
                                                                                  visitor IDs.
  -------------------------------------------------------------------------------------------------

### Analysis Questions

**3. Why is deque better than a list for the queue task?**

A deque removes an item from the front quickly by using `popleft()`.
With a list, using `pop(0)` requires the other elements to shift one
place to the left, which can become slow when the queue is long. For
only six customers, the difference is not noticeable, but deque is the
suitable structure for a first-in, first-out queue.

**4. What would go wrong if you used a list instead of a set to count
unique visitors?**

A list keeps duplicate values. If I used `len(log)`, the result would be
6 instead of 4 because U3 and U1 appear more than once. I would need to
check whether each visitor is already in the list before adding it. A
set removes duplicates automatically, so `len(set(log))` gives the
correct number of unique visitors.

### Reflection

**1. Which prediction in Lab 3 was wrong, and what did you learn from
it?**

All of my Lab 3 predictions matched the actual output, but the stack was
the one I was least sure about at first. I almost thought undoing three
actions would remove the first three actions, which were type A, type B,
and bold. Then I remembered that `pop()` removes the last item added,
following the last-in, first-out rule. Because of this, delete, type C,
and bold were removed, leaving type A and type B. I learned to trace a
stack from the end of the list and to check which end each data
structure removes from.

**2. Where could you use a dictionary or a set in your future project?**

In my future project, I can use a dictionary to count items and look up
data using a key, such as the quantity of each item in an inventory or a
student record using an ID number. A dictionary can make looking up
information faster and cleaner than searching through a list each time.
I can use a set to keep unique values, such as the unique users who
logged in or unique tags. A set also helps prevent duplicate entries
without needing extra checks.

### Conclusion

The queue, stack, dictionary, and set each have different uses. The
queue follows first-in, first-out, while the stack follows last-in,
first-out. A dictionary stores values using unique keys, and a set keeps
only unique values. All of my predictions matched the actual outputs in
this activity.
