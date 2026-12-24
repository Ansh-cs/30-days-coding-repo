# dictionary for subject and their marks
subject_marks = {
    'computer': 89,
    'maths': 78,
    'english': 67,
}

# taking one more subject marks from user
print('Add one more subject and their marks in the dictionary')
key = input('Enter the subject name: ')
value = int(input('Enter the marks: '))

#adding the subject marks to the dictionary
subject_marks[key] = value

# handling error if the dictionay is empty
try:
    # finding the average marks and best subject
    marks = subject_marks.values()
    average_mark = sum(marks) / 4
    best_subject = max(marks)

    # printing average marks and best subject
    print(f'average marks: {average_mark}')
    print(f'best subject: {best_subject}')
except:
    print('No marks yet')