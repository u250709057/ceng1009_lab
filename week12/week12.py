# def combine_list(list1,list2):
#     combined = list1 + list2
#     print(combined)
#
#
#

# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
#
# a =[1,2,3,4,5]
# b =[4,5,6,7,8,9]
# print_common_elements(a,b)



#
# def check_palindrom(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0,elem)
#         if a_list == reversed_list:
#             print("Palindrom")
#         else:
#             print("Not Palindrom")
#
# a = [1,2,3,3,2,1]
# b = [4,5,6,7,8,9]
# check_palindrom(a)
# check_palindrom(b)


# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             second = elem
#         if second == None or elem > second:
#             second = elem
#     return second
#
#
# a = [1,3,5,11,6,9]
# print(second_largest(a))


#
# def filter_range(a_list):
#     result = []
#     for i in a_list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
#
#
# a =[1,2,3,4,33,46,47,51]
# print(filter_range(a))



#
# def interleaveStrings(str1, str2):
#     result = ""
#     for i in range(len(str1)):
#         result += str1[i] + str2[i]
#     return result
#
#
# print(interleaveStrings("CAT", "DOG"))

#
# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total =total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))



# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("enter score:"))
# while score  != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("enter score:"))
#
#
# print("Paseed", passed)
# print("Failed", failed)
# if count ==0:
#     print("No scores entered")
# else:
#     print("average:",total/count)





