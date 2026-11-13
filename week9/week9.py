# def is_odd(n):
#     return n % 2 == 1
# # print(is_odd(12))
import string
from operator import truediv
from unittest import result


# def is_leapyear(year):
#     if year % 400 == 0:
#         return True
#     elif year % 100 == 0:
#         return False
#
#     elif year % 4 == 0:
#         return True
#     else:
#         return False
#
# print(is_leapyear(2014))


#
#
# def print_triangular_numbers(n):
#     total =0
#     for i in range(1,n+1):
#         total = total + 1
#         print(1,total)
# print_triangular_numbers(5)





# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True
# print (is_prime(7))




#
# def reserve(s):
#     result = ""
#     for ch in s:
#         result = result + ch
#     return result
# print(reserve("Hello World"))


#
# def reserve_slice(s):
#     return s[::-1]
#
# print(reserve_slice('Hello World'))



# def remove_all_occurrences(sub,s):
#     return s.replace(sub,"")
# print(remove_all_occurrences("He","Hello World"))


# def substitute(message,key):
#     alphabet = "abcdefghijklmnoprstuvwxy"
#     result = ""
#     for ch in message:
#        index = alphabet.find(ch.lower())
#        if index == -1:
#            result = result + ch
#        elif ch.isupper():
#            result = result +key[index].upper()
#        else:
#            result = result + key[index].lower()
#     return result
#
# key = "qwertyuıopğüişlkdjhgfdsvbn"
# print(substitute("Hello World", key))



#
# def remove_dups(s):
#     result = ""
#     for ch in s:
#         if ch not in result.lower():
#             result = result + ch
#     return result
#
# print(remove_dups("hello world"))
