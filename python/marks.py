import numpy as np

# Marks of students ( Students : row wise, Marks = column wise)
marks = np.array([
        [88,92,85,78],
        [76,85,90,89],
        [92,88,95,94],
        [65,70,72,68],
        [90,95,91,99]
     ])

# Calculates total and average marks of each student
total_marks = np.sum(marks,axis=1)
average_marks = np.mean(marks, axis=1)
for i in range(len(marks)):
    print("Student",(i+1), ": Total Marks =", total_marks[i], ", Average mraks = ",average_marks[i])

# Finds the topper and lowest scorer 
top_score = np.argmax(total_marks)
low_score = np.argmin(total_marks)
print("\nTOPPER : Student",(top_score+1), "with total marks",total_marks[top_score])
print("\nLOWER : Student",(low_score+1), "with total marks",total_marks[low_score])

# Finds the students who have scored above 90
above_90 = np.any(marks>90, axis=1)
above_90_stu = np.where(above_90)[0]+1
print("\nStudents who scored above 90 are :",above_90_stu)

#Finds the average of each subjects
subject_avg = np.mean(marks, axis=0)
subjects = ['Maths','English','Science','Hindi']

for i,avg in enumerate(subject_avg):
    print("Average in",subjects[i],":",avg)

high_sub = np.argmax(subject_avg)
low_sub = np.argmin(subject_avg)
print("Highest average subject :",subjects[high_sub]," with an average of",subject_avg[high_sub])
print("Lowest average subject :",subjects[low_sub]," with an average of",subject_avg[low_sub])
print("\n************ THANK YOU ****************\n")