
# # # arr1 = []
# # # for i in range(10):
# # #     num = int(input(f"Enter element {i + 1}: "))
# # #     arr1.append(num)

# # # sum = 0
# # # for num in arr1:
# # #     sum += num
# # # # print("Sum of all elements:", sum)


# # # # arr = []
# # # # for i in range(20):
# # # #     num = int(input(f"Enter element {i + 1}: "))
# # # #     arr.append(num)

# # # # arr.sort()
# # # # print("Minimum 3 elements are:", arr[:3])
# # # # print("Maximum 3 elements are:", arr[-3:])
# # # 



# # # arr = []

# # # for i in range(10):
# # #     arr.append(int(input(f"Enter element {i + 1}: ")))

# # # arr.reverse()

# # # print("Reversed array:", arr)

# # count = [0] * 101   

# # for i in range(3):
# #     mark = int(input("Enter marks: "))
# #     count[mark] += 1

# # for mark in range(101):
# #     print(count[mark], "students got", mark)


# #     c1 = c2 = c3 = c4 = c5 = 0
# #     c6 = c7 = c8 = c9 = c10 = 0


# #     for i in range(30):
# #         mark = int(input("Enter marks: "))

# #         if mark <= 10:
# #             c1 += 1
# #         elif mark <= 20:
# #             c2 += 1
# #         elif mark <= 30:
# #             c3 += 1
# #         elif mark <= 40:
# #             c4 += 1
# # #         elif mark <= 50:
# # #             c5 += 1
# # #         elif mark <= 60:
# # #             c6 += 1
# # #         elif mark <= 70:
# # #             c7 += 1
# # #         elif mark <= 80:
# # #             c8 += 1
# # #         elif mark <= 90:
# # #             c9 += 1
# # #         else:
# # #             c10 += 1


# # #     print("0 to 10 :", c1)
# # #     print("11 to 20 :", c2)
# # #     print("21 to 30 :", c3)
# # #     print("31 to 40 :", c4)
# # #     print("41 to 50 :", c5)
# # # #     print("51 to 60 :", c6)
# # # #     print("61 to 70 :", c7)
# # # #     print("71 to 80 :", c8)
# # # #     print("81 to 90 :", c9)
# # # #     print("91 to 100 :", c10)
# # # n = int(input("Enter a number: "))
 
# # # fact = 1

# # # for i in range(1, n + 1):
# # #     fact = fact * i

# # # print("Factorial of", n, "is", fact)


# # # total = 0

# # # # for i in range(10):
# # # #     num = int(input("Enter number: "))
# # # #     total = total + num

# # # # average = total / 10

# # # # print("Average is:", average)

# # # # x = float(input("Enter speed of train (km/hr): "))
# # # # y = float(input("Enter time taken (seconds): "))


# # # # speed = (x * 1000) / 3600

# # # # length = speed * y

# # # # print("Length of the train is:", length, "meters")



# # # X = float(input("Enter speed of first train (km/hr): "))
# # # Y = float(input("Enter speed of second train (km/hr): "))
# # # a = (X * 1000) / 3600
# # # b = (Y * 1000) / 3600
# # # relative_speed = a+ b

# # # distance = 500 

# # # time = distance / relative_speed

# # # print("Time taken by the slower train to pass the driver is:", time, "seconds")

# # # n = input("Enter a number: ")

# # # count = 0
# # # for i in n:
# # #     count += 1

# # # print("Number of digits:", count)


# # n = float(input("Enter a decimal number: "))

# # bin = ""
# # n = int(n) 

# # for i in range(n):
# #     if n == 0:
# #         break
# #     rem = n % 2
# #     bin = str(rem) + bin
# #     n = n // 2

# # print("Binary representation:", bin)

# # binary = input("Enter a binary number: ")

# # decimal = 0
# # power = 0
# # for digit in binary[::-1]:
# #     decimal = decimal + int(digit) * (2 ** power)
# #     power += 1

# # print("Decimal equivalent:", decimal)

# n = int(input("Enter a number: "))

# for i in range(2, n + 1):
#     if n % i == 0:
#         print("Smallest exact divisor other than 1 is:", i)
#         break
