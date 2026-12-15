# CPE 038 -- Laboratory Activity 2

## Lab 2 Report: Programming Paradigms

### Results

Both the procedural and object-oriented versions produced the same
output:

``` text
S01 84.33 PASSED
S02 69.00 FAILED
S03 91.67 PASSED
S04 67.33 FAILED
S05 81.33 PASSED
Class average: 78.73
```

### Comparison: Adding the Class Average

  -----------------------------------------------------------------------
  Version                             Places changed to add the class
                                      average
  ----------------------------------- -----------------------------------
  Procedural                          I changed one function,
                                      `summary()`. I added a `total`
                                      variable, added each student's
                                      average to it inside the loop, and
                                      added one print line for the class
                                      average. This required 3 added
                                      lines and no new functions.

  Object-oriented                     I did not change the `Student`
                                      class or its methods. I added 2
                                      lines at the end of `oop.py`: one
                                      to compute the class average and
                                      another to print it.
  -----------------------------------------------------------------------

### Analysis Questions

**1. Which version was easier to extend, and why?**

The object-oriented version was easier to extend. I did not need to
change the `Student` class, and I only added 2 lines at the end of
`oop.py` because I could reuse the existing `average()` method. In the
procedural version, I had to edit `summary()` by adding a running total
and another print statement. This made the function handle both the
student summaries and the class average.

**2. Which version better shows objects with specialized roles? Point to
the code.**

The object-oriented version better shows objects with specialized roles.
In `oop.py`, each student is represented by a `Student` object that
stores its own data through `self.sid` and `self.scores`. It also has
methods such as `s.average()` and `s.status()`. The data and operations
are grouped in one class. In `procedural.py`, the student records are
tuples, and the functions `average(record)` and `summary(records)`
process them from outside the data.

### Conclusion

Both programming styles produced matching results. However, the
object-oriented version was easier to extend for this activity because
the `Student` class already contained the methods needed to calculate
each student's average and status.
