sum_of_all=0
for i in range(1,11):
    sum_of_all=sum_of_all+i

print(sum_of_all)


input_number = 6

for i in range(1, input_number + 1):
    # Calculate cube and print with formatting
    print(f"Current Number is : {i}  and the cube is {i ** 3}")

# Exercise 8. Count occurrences of a specific element in a list

list1 = [20, 20, 10, 30, 10, 40, 50]
target = int(input("Enter a number: "))
count = 0
for i in list1:
    if i==target:
        count+=1

print(f"{target} appears {count} times")

my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# range(start, stop, step)
for i in range(1, len(my_list), 2):
    print(my_list[i], end=" ")
