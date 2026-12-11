# Dictionary = {}
# string = " this is a example of string text"
# print(string),
# for char in string:
#     char_l = char.lower()
#     if char_l in Dictionary:
#         Dictionary[char_l] += 1
#     else:
#         Dictionary[char_l] = 1
# print(dict(sorted(Dictionary.items())))


#
# def letterTable(text):
#     alphabet = "abcdefghjklmnopqrstuvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#         else:
#             count[ch] =  1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("Enter a sentence: ")
# letterTable(sentence)


#
# def letterTable(text):
#     text = text.lower()
#     for letter in "abcdefghjklmnopqrstuvwxyz":
#         n = text.count(letter)
#         if n > 0:
#             print(letter, n)


# def add_fruit(inventory,fruit,quantity=0):
#     if fruit in inventory:
#         inventory[fruit]+=quantity
#     else:
#         inventory[fruit]=quantity
#
#
# new_inventory={}
# add_fruit(new_inventory,"strawberries",10)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,"strawberries",25)
# print(new_inventory)
# add_fruit(new_inventory,"bananas")
# print(new_inventory)

#
# def translator(sentence):
#     pirate ={ "sir": "matey","hotel": "fleabag inn","student": " swabbie","boy":"matey",
#               "madam": "proud beauty","professor": "foulblaggart", "hello": "avest",
#               "students": "swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translator("hello there students"))



# grades = {
#     "Ayşe": [85, 92, 78],
#     "Mehmet": [55, 61, 48],
#     "Zeynep": [90, 88, 95],
#     "Can": [70, 65, 80],}
#
#
# def average(scores):
#   if len(scores) == 0:
#     return 0
#   total = 0
#   for score in scores:
#     total += score
#   return total / len(scores)
#
#
# # Helper from Lab 8
# def getGrade(mark):
#   if mark >= 90:
#     return "A"
#   elif mark >= 80:
#     return "B"
#   elif mark >= 70:
#     return "C"
#   elif mark >= 60:
#     return "D"
#   else:
#     return "F"
#
#
# def reportCard(grades):
#   for name in grades:
#       avg = average(grades[name])
#       print(name, round(avg,1), getGrade(avg))
#
#
# def topStudent(grades):
#   best_student = None
#   highest_avg = -1
#   for name, scores in grades.items():
#     avg = average(scores)
#     if avg > highest_avg:
#       highest_avg = avg
#       best_student = name
#   return best_student
#
#
#
# reportCard(grades)
# print("Top student:", topStudent(grades))




