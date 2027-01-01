# WinterBootCamp-GPA-Calculator
GPA Calculator 🎓  My second beginner Python project that takes your courses and marks, then shows your average and a letter grade and grade point (out of 9, York University Marking Scheme) for each course. I built it during winter break after my first semester of CS and during my Winter-Boot-Camp challenge to learn independently.
## Features ✨
- Simple Tkinter window
- Letter grade, grade point and comment for each course
- Overall average of your marks
- Error messages for invalid input

## How to run 🚀
Requires Python 3.10 or newer with Tkinter.

```
python gpa_calculator.py
```

Enter your courses like this, then click **Calculate**:

```
{"Course-1": mark-1, "course-2": mark-2}
```

## My mistakes and fixes 🛠️

| What went wrong | How it was fixed |
|---|---|
| Used `Dict[str, int]` as if it were a real dictionary | Used an actual dictionary of courses and marks |
| Compared all the marks at once to a number | Made `grade_letter` grade one mark at a time |
| Wrote a backwards range (`59 <= x <= 55`) and left gaps between ranges | Checked from highest to lowest with `if`/`elif` |
| Output had unwanted brackets | Gave each variable its own `{}` in the f-string |
| `None` appeared in the output | Stopped printing a function that returns nothing |
| Passed the average to `display_marks` | Passed the dictionary instead |
| Assertions checked whether marks were dictionary keys | Checked data types with `isinstance` |
| A `for ... else` printed "invalid input" for valid data | Removed the `else` |
| Input instructions had quotes in the wrong places | Showed a correct example |

## What I learned 📚
- The difference between returning and printing
- Looping through a dictionary with `.items()`
- Knowing what type each function expects
- Testing edge cases, such as 89.5, 0 and 100
- Turning a terminal program into a GUI

## Next steps 💡
- Weight the GPA by course credits, converting each course to points first
- Check that marks are between 0 and 100
- Save courses to a JSON file
- Add courses one at a time instead of typing a dictionary
- Add a "what mark do I need?" feature

## Acknowledgements 🤝
I used Claude to refine the code and guide me through buidling the Tkinter version.
