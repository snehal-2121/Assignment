#1. Create a NumPy array from a list
arr = np.array([1, 2, 3, 4, 5])
print(arr)


#2. Find the element at index 2
arr = np.array([10, 20, 30, 40])
print(arr[2])


#3. Create an array containing integers from 1 to 10
arr = np.arange(1, 11)
print(arr)


#4. Create a NumPy array containing five zeros
arr = np.zeros(5)
print(arr)


#5. Create a 3 × 3 array containing only ones
arr = np.ones((3, 3))
print(arr)


#6. Find the shape of a 2D array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)


#7. Find the number of dimensions of an array
arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.ndim)


#8. Extract elements from operator import index
import numbers

from index 1 to index 3.
arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])


#9. Multiply every element by 10
arr = np.array([1, 2, 3, 4, 5])
arr = arr * 10
print(arr)


#10. Find sum, mean, maximum and minimum
arr = np.array([12, 5, 8, 20, 15])

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))


#11. Extract only even numbers
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print(arr[arr % 2 == 0])


#12. Sort an array in ascending order
arr = np.array([5, 2, 8, 1, 9, 3])
print(np.sort(arr))


#13. Find indices of elements greater than 50
arr = np.array([10, 60, 30, 80, 45, 90])

print(np.where(arr > 50))


#14. Reshape an array into a 2 × 3 array
arr = np.array([1, 2, 3, 4, 5, 6])

new_arr = arr.reshape(2, 3)
print(new_arr)


#15. Perform addition, subtraction, multiplication and division
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


#16. Perform matrix multiplication
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

print(np.dot(a, b))


#17. Find the transpose of a matrix
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.T)


#18. Replace all values greater than 3 with 100
arr = np.array([1, 2, 3, 4, 5])

arr[arr > 3] = 100
print(arr)


#19. Create a 5 × 5 array and extract the second row and third column
arr = np.arange(1, 26).reshape(5, 5)

print("Second Row:", arr[1])
print("Third Column:", arr[:, 2])


#20. Find row sums, column sums, overall mean and elements greater than 45
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Row Sums:", np.sum(arr, axis=1))
print("Column Sums:", np.sum(arr, axis=0))
print("Overall Mean:", np.mean(arr))
print("Elements > 45:", arr[arr > 45])


#21. Create an array containing all even numbers from 2 to 20
arr = np.arange(2, 21, 2)
print(arr)


#22. Create 10 equally spaced values between 0 and 1
arr = np.linspace(0, 1, 10)
print(arr)


#23. Find the index of the maximum value
arr = np.array([3, 7, 2, 9, 4, 8])

print(np.argmax(arr))


#24. Reverse an array
arr = np.array([10, 20, 30, 40, 50])

print(arr[::-1])


arr = np.array([10, 20, 30, 40, 50])

print(arr[::-1])


#25. Find unique values in an array
arr = np.array([1, 2, 2, 3, 4, 4, 5])

print(np.unique(arr))


#26. Count elements greater than 25
arr = np.array([10, 30, 15, 40, 25, 50])

print(np.sum(arr > 25))


#27. Convert a 1D array into a 3 × 3 array
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

new_arr = arr.reshape(3, 3)
print(new_arr)


#28. Flatten a 2D array into a 1D array
arr = np.array([[1, 2], [3, 4], [5, 6]])

print(arr.flatten())


#29. Concatenate two arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b)))


#30. Split an array into three equal parts
arr = np.array([1, 2, 3, 4, 5, 6])

result = np.split(arr, 3)

print(result)


#31. Find the standard deviation
arr = np.array([10, 20, 30, 40, 50])

print(np.std(arr))


#32. Find the variance
arr = np.array([2, 4, 6, 8, 10])

print(np.var(arr))


#33. Calculate the cumulative sum
arr = np.array([1, 2, 3, 4, 5])

print(np.cumsum(arr))


#34. Calculate the cumulative product
arr = np.array([1, 2, 3, 4, 5])

print(np.cumprod(arr))


#35. Replace all odd numbers with -1
arr = np.array([1, 2, 3, 4, 5, 6, 7])

arr[arr % 2 != 0] = -1

print(arr)


#36. Find the maximum value in each row
arr = np.array([
    [1, 5, 3],
    [8, 2, 6],
    [4, 9, 7]
])

print(np.max(arr, axis=1))


#37. Find the minimum value in each column
arr = np.array([
    [5, 2, 8],
    [1, 7, 3],
    [6, 4, 9]
])

print(np.min(arr, axis=0))


#38. Create a 4 × 4 identity matrix
arr = np.eye(4)

print(arr)


#39. Generate a 3 × 3 matrix of random integers between 1 and 20
arr = np.random.randint(1, 21, size=(3, 3))

print(arr)


#40. Find common elements between two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])

print(np.intersect1d(a, b))


#First, create the dataset:
import numpy as np

students = np.array([
    [18, 95, 85],
    [19, 85, 70],
    [20, 75, 90],
    [18, 92, 65],
    [21, 60, 80]
])

print(students)


#1. Get the shape of the matrix
print(students.shape)


#2. Find the average age of students
print(np.mean(students[:, 0]))


#3. Extract the Math marks of all students
print(students[:, 1])



#4. Find the highest Science mark
print(np.max(students[:, 2]))



#5. Get the details of students who scored more than 90 in Math
result = students[students[:, 1] > 90]

print(result)


#6. Increase the Math marks of all students by 5
students[:, 1] += 5

print(students)


#7. Find how many students are younger than 19
count = np.sum(students[:, 0] < 19)

print(count)


#8. Calculate average marks in each subject (column-wise mean)
print(np.mean(students[:, 1:3], axis=0))


#9. Get data of students who scored at least 80 in both subjects
result = students[
    (students[:, 1] >= 80) &
    (students[:, 2] >= 80)
]

print(result)


#10. Replace all Science marks below 75 with 0
students[students[:, 2] < 75, 2] = 0

print(students)