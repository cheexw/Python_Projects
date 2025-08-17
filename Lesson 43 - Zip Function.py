#Lesson 43 - Zip Function

username = ["xxxhangxxx", "__bryan__", "itzericccc", "muhamaddd"]
password = ("123", "456", "789", "000")

user = zip(username, password)
print(user)
'''user_list = list(user)
print(user_list)'''

user_dict = dict(user)
print(user_dict)

for key, value in user_dict.items():
    print(f"{key} : {value}")


#What if the two groups has different len?
username_2 = ["xxxhangxxx", "__bryan__", "itzericccc", "muhamaddd"]
password_2 = ("123", "456", "789")

user_2 = zip(username_2, password_2)
print(user_2)

user_list_2 = list(user_2)
print(user_list_2) #Only 3 datas is processed


#What if more than 2 groups is entered?
username_3 = ["xxxhangxxx", "__bryan__", "itzericccc", "muhamaddd"]
password_3 = ("123", "456", "789", "000")
birthday_3 = ["060808", "070901", "041230", "020202"]

user_3 = zip(username_3, password_3, birthday_3)
print(user_3)

user_list_3 = list(user_3)
print(user_list_3)

'''user_dict_3 = dict(user_3)
print(user_dict_3)'''
#Unable to convert to dict

