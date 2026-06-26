# file=open("sample.txt","r")
# print(file.read())
# file.close()

# file=open("sample.txt","w")
# file.write("hello python")
# file.close()

# file=open("sample.txt","a")
# file.write("learning file handlimg")
# file.close()

# import os
# if os.path.exist("sample.txt"):
#     os.remove("sample.txt")
#     print("file deleted")
# else:
#     print("file does not exist")

# import os 
# os.remove("sample.txt")
# print("file deleted successfully")

# file=open("sample.txt","r")
# print(file.readline())
# file.close()

# file=open("sample.txt","r")
# print(file.readlines())
# file.close()

# file=open("sample.txt","w")
# file.writelines("hello python")
# file.close()

# with open("sample.txt","r") as f:
#     print(f.read())

# file = open("para.txt", "r")
# text = file.read()
# file.close()
# count = 0
# result = ""
# for ch in text:
#     if ch in "aeiou":
#         count += 1
#         result += ch.upper()
#     else:
#         result += ch
# print("Number of vowels:", count)
# print(result)


# vowels = "aeiouAEIOU"
# vowel_count = 0
# # Read the file
# with open("para.txt", "r") as f:
#     content = f.read()
# # Count vowels
# for char in content:
#     if char in vowels:
#         vowel_count += 1
# # Change vowels to uppercase
# new_content = ""
# for char in content:
#     if char in "aeiou":
#         new_content += char.upper()
#     else:
#         new_content += char
# # Write back to file
# with open("para.txt","w") as f:
#     f.write(new_content)
# print(f"Vowels found: {vowel_count}")
# print("Vowels changed to uppercase")



# file = open("sample1.txt", "w")
# file.close()
# print("File created")

# file = open("details.txt", "w")
# file.write("Name: John\n")
# file.write("Age: 20")
# file.close()

# print("Data written successfully")
# file = open("details.txt", "r")
# data = file.read()
# print(data)
# file.close()

# file = open("details.txt", "a")
# file.write("City: Kochi")
# file.close()
# print("Content appended successfully")


# file = open("details.txt", "r")
# data = file.read()
# print("Characters:", len(data))
# file.close()


# file = open("details.txt", "r")
# data = file.read()
# words = data.split()
# print("Words:", len(words))
# file.close()

# file = open("details.txt", "r")
# lines = file.readlines()
# print("Lines:", len(lines))
# file.close()

# file = open("details.txt", "r")
# for i in range(5):
#     line = file.readline()
#     if not line:
#         break
#     print(line, end="")
# file.close()

# source = open("source.txt", "r")
# data = source.read()
# source.close()
# target = open("target.txt", "w")
# target.write(data)
# target.close()
# print("File copied successfully")


# file1 = open("file1.txt", "r")
# file2 = open("file2.txt", "r")
# data1 = file1.read()
# data2 = file2.read()
# merged = open("merged.txt", "w")
# merged.write(data1)
# merged.write("\n")
# merged.write(data2)
# file1.close()
# file2.close()
# merged.close()
# print("Files merged successfully")


# file=open("sample.txt","r")
# data=file.read()
# count=0
# for ch in data:
#     if ch.lower() in "aeiou":
#         count+=1
# print(count)
# file.close()


# file=open("sample.txt","r")
# data=file.read()
# data=data.replace("old","new")
# file=open("sample.txt","w")
# file.write(data)
# file.close()


# file=open("sample.txt","r")
# data=file.read()
# data=data.replace(" ","")
# file=open("sample.txt","w")
# file.write(data)
# file.close()

# f1=open("sample.txt","r")
# f2=open("upper.txt","w")
# f2.write(f1.read().upper())
# f1.close()
# f2.close()

# file=open("sample.txt","r")
# words=file.read().split()
# print(max(words,key=len))
# file.close()

# file=open("sample.txt","r")
# words=file.read().split()
# for word in set(words):
#     print(word)
# file.close()


# file=open("sample.txt","r")
# lines=file.readlines()
# unique=set(lines)
# file=open("new.txt","w")
# file.writelines(unique)
# file.close()

# exception handlimg

# # ZeroDivisionError
# try:
#     a = 10 / 0
# except ZeroDivisionError:
#     print("Cannot divide by zero")


# # ValueError
# try:
#     n = int(input("Enter number: "))
# except ValueError:
#     print("Invalid input")


 # FileNotFoundError
# try:
#     file = open("abc.txt", "r")
# except FileNotFoundError:
#     print("File not found")


# # IndexError
# try:
#     a = [1, 2, 3]
#     print(a[5])
# except IndexError:
#     print("Index error")


# # KeyError
# try:
#     d = {"a": 1}
#     print(d["b"])
# except KeyError:
#     print("Key not found")


# # TypeError
# try:
#     print("5" + 5)
# except TypeError:
#     print("Type error")


# # Multiple Exceptions
# try:
#     x = int(input("Enter value: "))
#     print(10 / x)
# except ValueError:
#     print("Value error")
# except ZeroDivisionError:
#     print("Zero division")


# # Nested Try
# try:
#     try:
#         print(10 / 0)
#     except ZeroDivisionError:
#         print("Inner error")
# except Exception:
#     print("Outer error")


# # Finally Block
# file = None
# try:
#     file = open("sample.txt")
#     print(file.read())
# except FileNotFoundError:
#     print("File not found")
# finally:
#     if file:
#         file.close()
#     print("File closed")


# # Else Block
# try:
#     a = 10 / 2
# except Exception:
#     print("Error")
# else:
#     print("No error")


# # Custom Exception - Balance
# class BalanceError(Exception):
#     pass

# try:
#     balance = 1000
#     withdraw = 2000

#     if withdraw > balance:
#         raise BalanceError("Insufficient balance")

# except BalanceError as e:
#     print(e)


# # Custom Exception - Password
# class PasswordError(Exception):
#     pass

# try:
#     password = input("Enter password: ")

#     if password != "python123":
#         raise PasswordError("Invalid password")

#     print("Login successful")

# except PasswordError as e:
#     print(e)


# # Custom Exception - Voting Age
# class AgeError(Exception):
#     pass

# try:
#     age = int(input("Enter age: "))

#     if age < 18:
#         raise AgeError("Not eligible for voting")

#     print("Eligible")

# except AgeError as e:
#     print(e)


# # Custom Exception - Marks
# class MarksError(Exception):
#     pass

# try:
#     marks = int(input("Enter marks: "))

#     if marks < 0:
#         raise MarksError("Negative marks not allowed")

#     print("Marks:", marks)

# except MarksError as e:
#     print(e)


# # Custom Exception - Stock
# class StockError(Exception):
#     pass

# try:
#     stock = 0

#     if stock == 0:
#         raise StockError("Product out of stock")

# except StockError as e:
#     print(e)