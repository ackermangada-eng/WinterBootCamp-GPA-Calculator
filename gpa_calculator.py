import tkinter as tk
import ast
from typing import Dict


window = tk.Tk()

window.title('Simple GPA Calculator :)')
window.geometry('580x380')

#welcomes the user
welcome = tk.Label(window, text="Welcome to the GPA Calculator! ><"
                   , fg='Red', bg='white', font=('Normal', 15))
welcome.pack(pady=10)

tk.Label(window, text='Enter your courses like {"course1": mark1, "course2": mark2}').pack()


courses_grades = {} # initialize an empty dict

def user_input(courses_grades: Dict[str, int | float]) -> float:
    '''
    :param courses_grades: a dictionary of subjects and their marks
    :return: an integer that is the gpa : total marks / num of subjects'''

    assert isinstance(courses_grades, dict), 'invalid input, insert a dictionary'
    assert len(courses_grades) > 0, 'enter at least one course and its grade'
    assert all(isinstance(subj, str) for subj in courses_grades.keys()), 'invalid input, course must be a string'
    assert all(isinstance(mark, int | float) for mark in courses_grades.values()), 'invalid input, grade must be a number'

    ms = courses_grades.copy()
    num_of_courses = len(ms.keys())
    total_gpa = sum(ms.values()) / num_of_courses
    return round(total_gpa, 3)

#stays the same
def grade_letter(grade):

    assert isinstance(grade, int | float), 'invalid input, grade must be a numerical value'
    #remove <=
    if grade >= 90:
        return 'A+, Exceptional, KEEP THE AMAZING WORK'
    elif grade >= 80:
        return 'A, Excellent, KEEP THE AMAZING WORK'
    elif grade >= 75:
        return 'B+, Very Good :)) KEEP GOING'
    elif grade >= 70:
        return 'B, Good, :)) KEEP GOING'
    elif grade >= 65:
        return 'C+, Competent, EH ALMOST THERE'
    elif grade >= 60:
        return 'C, Fairly Competent, EH ALMOST THERE'
    elif grade >= 55:
        return 'D+, Passing, CAN DO BETTER'
    elif grade >= 50:
        return 'D, Marginally Passing, CAN DO BETTER'
    elif grade >= 40:
        return 'E, Marginally Failing, NO COMMENT'
    else:
        return 'F, Failing, NO COMMENT'

# we called the grade_letter function specifically for the mark given for every course in here
def display_marks(courses_grades):
    text = f'your courses and marks displayed: '
    for course, grade in courses_grades.items():
        text += f'{course}: {grade} ({point_form(grade)} -> {grade_letter(grade)})\n'
    return text


#convert to point form for an actual GPA out of 9 points (York Univ point format), stays the same.
def point_form(grade):
    assert isinstance(grade, int | float), 'invalid input, grade must be a numerical value'
    if grade >= 90:
        return '9'
    elif grade >= 80:
        return '8'
    elif grade >= 75:
        return '7'
    elif grade >= 70:
        return '6'
    elif grade >= 65:
        return '5'
    elif grade >= 60:
        return '4'
    elif grade >= 55:
        return '3'
    elif grade >= 50:
        return '2'
    elif grade >= 40:
        return '1'
    else:
        return '0'


result = tk.Entry(window, width=35)
# to find the gpa call the user_input with the argument 'ms' that will pass the Dict
def calculate():
    try:
        ms = ast.literal_eval(entry.get().strip())
        gpa = user_input(ms)
        summary = f'Your average is {gpa}: {point_form(gpa)} -> {grade_letter(gpa)}'
        result.config(text=f'{summary}\n\n{display_marks(ms)}')
    except (ValueError, SyntaxError):
        result.config(text='invalid input, check your quotes and brackets')
    except AssertionError as error:
        result.config(text=str(error))


entry = tk.Entry(window, width=50)
entry.pack(pady=5)

tk.Button(window, text='Calculate', command=calculate).pack(pady=5)

result = tk.Label(window, text='', wraplength=500, justify='left')
result.pack(pady=10)

window.mainloop()


