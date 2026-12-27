# Python Basics - Practice Tasks
# 10 beginner-level exercises covering variables, data types,
# type conversion, arithmetic operators, and basic calculations.

# 1. Calculate the area of a rectangle.
# Area = Length * Width
length = 23
width = 2
area = length * width
print("1. Area of rectangle:", area)


# 2. Convert "150" into an integer and "25.5" into a float.
# Add both numbers.
number_1 = int("150")
number_2 = float("25.5")
print("2. Sum:", number_1 + number_2)


# 3. Calculate the total bill for 5 pens at ₹10 each
# and 3 notebooks at ₹40 each.
pen_quantity = 5
pen_price = 10
notebook_quantity = 3
notebook_price = 40

total_pen_cost = pen_quantity * pen_price
total_notebook_cost = notebook_quantity * notebook_price
total_bill = total_pen_cost + total_notebook_cost
print("3. Total bill:", total_bill)


# 4. Perform arithmetic operations using 45 and 12.
x = 45
y = 12
print("4. Addition:", x + y)
print("   Subtraction:", x - y)
print("   Multiplication:", x * y)
print("   Division:", x / y)
print("   Floor division:", x // y)
print("   Modulus (remainder):", x % y)


# 5. Calculate the average of five subject marks.
maths = 40
statistics = 38
computer_science = 40
english = 33
urdu = 40

number_of_subjects = 5
total_marks = maths + statistics + computer_science + english + urdu
average_marks = total_marks / number_of_subjects
print("5. Average marks:", average_marks)


# 6. Convert 2500 into a string and display its data type.
number = 2500
new_number = str(number)
print("6. Converted value:", new_number)
print("   Data type:", type(new_number))


# 7. Calculate average speed.
# Speed = Distance / Time
distance = 120
time = 3
speed = distance / time
print("7. Average speed:", speed, "km/h")


# 8. Convert the product price from a string to a float
# and calculate the price of 4 products.
price = "499.50"
quantity = 4
new_price = float(price)
total_price = new_price * quantity
print("8. Price of 4 products:", total_price)


# 9. Convert minutes into hours and remaining minutes.
minutes = 178
hours = minutes // 60
remaining_minutes = minutes % 60
print("9. Hours:", hours)
print("   Remaining minutes:", remaining_minutes)


# 10. Calculate the total and average marks for three subjects.
subject_1 = 75
subject_2 = 80
subject_3 = 90
number_of_subjects = 3

total_marks = subject_1 + subject_2 + subject_3
average_marks = total_marks / number_of_subjects
print("10. Total marks:", total_marks)
print("    Average marks:", average_marks)
