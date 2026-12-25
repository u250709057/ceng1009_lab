# def divide(a,b):
#     try:
#         print("Program is starting")
#         result= a / b
#         print("the result is" ,result)
#     except ZeroDivisionError:
#         print("you can not make zero divisions")
#     print("program is finished")
#
#
# divide(2,3)
# divide(10,2)
# divide(10,0)

# def readpopsint():
#     while True:
#         text = input("Enter a  postive integer:")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n ,"Invalid input")
#         except ValueError:
#             print ( text , "is not  an integer ,try again")
#
#
# number = readpopsint()
# print("the number your entered", number)



# def  calculate(text):
#     parts = text.split()
#     if len(parts) == 3:
#         return " hatalı ifade"
#     op =  parts[1]
#     try:
#         a= float(parts[0])
#         b= float(parts[2])
#         if op == "+":
#             return a + b
#         elif op == "-":
#             return a - b
#         elif op == "*":
#             return a * b
#         elif op == "/":
#             return a / b
#         else:
#            return "bilinmeyen işlem"
#     except ValueError:
#         return " not a number"
#
#     except ZeroDivisionError:
#         return " you can not divide by zero"
#
#
#
# while True:
#     text = input("(operation to press q)")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data,index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you can't divide by zero")
#     else:
#         print("result",result)
#     finally:
#         print("the process is done")
#
# num = [4,0,5]
# process(num,0)
# process(num,1)
# process(num,7)
#
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
#
# def totalCost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total= total+ prices[item] * quantity
#         except ValueError:
#             print("invalid cart item")
#         except KeyError:
#             print("the key is not found")
#     return total
# print("total cost is " ,totalCost(prices,cart))



