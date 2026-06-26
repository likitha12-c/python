# # # # # # # # # # # # # # # n=int(input("enter a number"))
# # # # # # # # # # # # # # # a=0
# # # # # # # # # # # # # # # b=1
# # # # # # # # # # # # # # # print("fib0nacci series")
# # # # # # # # # # # # # # # for i in range(n):
# # # # # # # # # # # # # # #     print(a,end=" ")
# # # # # # # # # # # # # # #     c=a+b
# # # # # # # # # # # # # # #     a=b
# # # # # # # # # # # # # # #     b=c

# n=4
# for i in range(1,n+1):
#      print(" "*(n-i),end=" ")
#      print(" ". join([str(i)]*i))

# rows=3
# for i in range(1,rows+1):
#      print(" " * (rows-i),end=" ")
#      print(" * "*i)

# row=3
# for i in range(1,row+1):
#     for j in range(1,i+1):
#          print(j,end=" ")
#     print()

# n = 3
# num = 1

# for i in range(1, n + 1):
#     print("  " * (n - i), end="")  
#     for j in range(i):
#         print(num, end=" ")
#         num += 1
#     print()

# # # # # # # # # a=[1,2,3,4,5,6,79,33,46,]
# # # # # # # # # print(a)
# # # # # # # # # print(a[1])
# # # # # # # # # print(a[-1])
# # # # # # # # # print(a[0:2])
# # # # # # # # # print(len(a))
# # # # # # # # # print(a.append(4))
# # # # # # # # # print(a.insert(1,10))
# # # # # # # # # print(a.extend([5,6]))
# # # # # # # # # print(a+[7,8])
# # # # # # # # # print(a.remove(2))
# # # # # # # # # print(a.pop())
# # # # # # # # # print(a.pop(1))
# # # # # # # # # del a[0]
# # # # # # # # # print(a.index(3))
# # # # # # # # # print(a.count(2))
# # # # # # # # # print(a.sort())
# # # # # # # # # print(a.sort(reverse=True))
# # # # # # # # # print(a.reverse())
# # # # # # # # # print(sorted(a))
# # # # # # # # # print(a.copy())
# # # # # # # # # print(list("abc")) 
# # # # # # # # # print(a*2)     

# # # # # # # # squares=[x**2 for x in range(10)]
# # # # # # # # print(squares)

# # # # # # # even=[x for x in range(10)if x%2==0]
# # # # # # # print(even)

# # # # fruits=["apple","banana","cherry"]
# # # # upper_fruits=[fruit.upper()for fruit in fruits]
# # # # print(upper_fruits)

# # # tags=["even" if x%2==0.else"odd" for x in range(5)]
# # # print(tags)

# # t=(1,2,3)
# # print(t[1])
# # print(t[-1])
# # print(t[0:2])
# # print(tuple([1,2]))
# # print(list((1,2)))
# # print(+(1,2,3).index(2))
# # print(len(t))

# t=(1,2,3,4,5)
# print(t)
# j=(list((t)))
# j.insert(5,15)
# print(j)

# t=(1,2,"liki",3.2)
# a,b,c,d=t
# print(t)
# print(a,b,c,d)

# t=(2,2.5,"java",[2,6,0,7])
# print(t[3])
# print(t[3][2])
# t[3][2]=10
# print(t)

# a={}
# print(type(a))

# num=frozenset([1,2,3,4])
# print(num)

# s={1,2,3}
# print(s)
# print({1,2,2,3})
# print(len(s))
# s.add(4)
# print(s)
# s.update([5,6])
# print(s)
# s.remove(2)
# s.discard(2)
# s.pop()
# print(s)
# s.clear()
# print(s)

# a={1,3,5,6,8}
# b={2,4,7,8,10,4,1}
# print(a|b)
# print(a&b)
# print(a-b)
# print(a^b)
# x={"acchu","chinnu"}
# y={2.3,5.6}
# a.update(x,y)
# b.intersection_update({"hi",2,4,7,8})
# print(b)
# a.symmetric_difference_update({"hi",2,4,5,7,6,})
# print(a)
# a.difference_update({"hi",2,4,5,7,6,})
# print(a)
# print(a.issubset(b))
# print(a.issuperset(b))

# a={1,3,4,5}
# b=a.copy()
# print(max(a))
# print(min(a))
# print(sorted(a))
# print(sum(a))

# d={"a":1,"b":2}
# print(d.get("a"))
# print(len(d))
# print(d["a"])
# d["c"]=3
# print(d.update({"b":5}))
# print(d.setdefault("d",4))
# print(d.pop("a"))
# print(d.popitem())
# # print(d.clear())
# # del d["b"]
# print(d.keys())
# print(d.values())
# print(d.items())
# print(d.copy())

# print(dict([{1,'a'}]))
# print('a' in d)
# print("x" not in d)
# for k in d:
#     print(k)
# for v in d.values():
#      print(v)
# for k,v in d.items():
#         print(k,v)

# d={"name":"anu","age",24}
# d["city"]="kochi"
# print(d)

# x="likitha"
# y="shetty"
# print(x is not y)

# a=[1,2,3]
# b=[1,2,3]
# c=a
# print(a is b)
# print(a is c)
# print(id(a))
# print(id(b))
# print(id(c))

# point=(10,20)
# match point:
#     case(0,0):
#         print("origin")
#     case(0,y):
#         print(f"on y-axis at{y}")
#     case(x,0):
#         print(f"on x-axis at{x}")
#     case(x,y):
#         print(f"point at {x},{y}")

# x=10
# result="even" if x%2==0 else "odd"
# print(result)

# num=int(input("enter a number:"))
# reverse=0
# while num>0:
#     digit=num%10
#     reverse=reverse*10+digit
#     num=num//10
# print("reversed number:",reverse)

# num=int(input("enter a number:"))
# n=num
# digits=len(str(num))
# total=0
# while n>0:
#     digit=n%10
#     total+=digit**digits
#     n//=10
# if total==num:
#     print("armstrong number")
# else:
#     print("not an armstrong number")

# python_students={"Arun","Megha","Rahul","Sneha"}
# analytics_students={"Sneha","Rahul","Aman","Diya"}
# print("students enrolled in both courses:",python_students.union(analytics_students))
# print("students enrolled only in python:",python_students.difference(analytics_students))
# print("students enrolled only in analytics:",analytics_students.difference(python_students))
# print("unique students:",python_students.intersection(analytics_students))
# print("students enrolled in exactly one course:",python_students.symmetric_difference(analytics_students))

# customer1={"Samsung","Apple","OnePlus","Realme"}
# customer2={"Apple","Vivo","Oppo","Samsung"}
# print("common brand purchased by both customer:",customer1.intersection(customer2))
# print("all brands purchased:",customer1.union(customer2))
# print(" brand purchased only by customer1:",customer1.difference(customer2))
# print(" brands purchased by only one customer:",customer1.symmetric_difference(customer2))

# design_team={"Figma","Photoshop","Canva","Illustrate"}
# marketing_team={"Canva","Excel","Photoshop","powerBi"}
# print("tools used by both teams:",design_team.intersection(marketing_team))
# print("tools exclusive to the design:",design_team.difference(marketing_team))
# print(" all software tools used in the company:",design_team.union(marketing_team))
# print(" tools used by only one team:",design_team.symmetric_difference(marketing_team))

# cricket={"ajay","kiran","rohit","nisha"}
# football={"nisha",'rahul',"ajay","david"}
# print(cricket&football)
# print(cricket-football)
# print(football-cricket)
# print(cricket|football)

# electronics={"laptop","headphones","mouse","keyboard"}
# accesories={"keyboard","mousepad","laptop stand","headphones"}
# print(electronics&accesories)
# print(electronics-accesories)
# print(electronics|accesories)
# print(electronics^accesories)

# emp1={"python","java","sql","c"}
# emp2={"python","javascript","sql","go"}
# print(emp1&emp2)
# print(emp1-emp2)
# print(emp1&emp2)
# print(emp1^emp2)

# salary={"basic_salary":35000,"bonus":5000,"tax":2000}
# total_salary=salary["basic_salary"]+salary["bonus"]
# print(total_salary)
# final_salary=total_salary-salary["tax"]
# print(final_salary)
# yearly_salary=final_salary*12
# print(yearly_salary)
# print(yearly_salary//12)

# shop={"mobile_price":45000,"discount":5000,"gst":2000}
# shop["discount_price"]=shop["mobile_price"]-shop["discount"]
# shop["final_amount"]=shop["discount_price"]+shop["gst"]
# shop["half_amount"]=shop["final_amount"]/2
# shop["remainder"]=shop["half_amount"]%3
# print(shop)

# python_marks=85
# sql_marks=78
# powerbi_marks=90
# total_marks=(python_marks+sql_marks+powerbi_marks)
# print(total_marks)
# avg=total_marks/3
# print(avg)
# if python_marks>sql_marks:
#     print("greater")
# elif powerbi_marks==python_marks:
#     print("equal")
# else:
#     print("smaller")


# bill = {

#     "prod_price": 1200,
#     "quantity": 4,
#     "delivery_charge": 150
# }

# bill["total_product_price"] = bill["prod_price"] * bill["quantity"]
# bill["totalbill"] = bill["total_product_price"] + bill["delivery_charge"]

# if bill["totalbill"] > 5000:
#     print("Total bill is greater than 5000")
# else:
#     print("it is smaller")    

# print(bill)

# def find_square(num):
#    result=num*num
#     return result
# square=find_square(3)
# print('square:',square)


# import math
# square_root=math.sqrt(4)
# print("square root of 4 is",square_root)
# power=pow(2,3)
# print("2 to the power 3 is",power)

# def is_armstrong(a):
#     n=str(a)
#     c=len(n)
#     total=0
#     for i in n:
#         total+=int(i)**c
#     return total==a
# print(is_armstrong(351))

# def show_numbers(*nums):
#     print(nums)
# show_numbers(1,2,3,4)

# def greet(name="student"):
#     print("hello",name)
# greet()

# def show(a,b):
#     print(a,b)
# show(b=20,a=10)

# def show(a,b):
#     print(a,b)
# show(10,20)

# def display(**details):
#     print(details)
# display(name="anu",age=24,city="kochi")

# def divide(a,b,/):
#     return a/b
# print(divide(10,2))

# def multiply_all(*nums):
#     result=1
#     for num in nums:
#         result*=nums
# print(multiply_all(2,3,4))

# def total_cost(price, *, tax=0.18, tip=0):
#     return price + (price * tax) + tip
# print(total_cost(100, tip=10))


# def build_sentence(**words):
#     return " ".join(words.values())
# print(build_sentence(a="Python", b="is", c="fun"))

# def order_pizza(size, *toppings, crust="thin", **extras):
#     return {"size": size, "toppings": toppings, "crust": crust, "extras": extras }
# result = order_pizza("Large","mushrooms","onions",cheese="extra",delivery=True)

# print(result)

# company_name = "TechNova Solutions"
# employee_name = "Arjun Menon"
# employee_id = "TNX2026"
# department = "Data Analytics"
# skills = ["Python", "SQL", "Excel", "Power BI", "Tableau"]
# monthly_salary = 45000
# bonus = 5000
# working_days = 26
# absent_days = 2
# project_details = (
# "Customer Churn Analysis",
# "Completed",
# "Power BI Dashboard"
# )
# email = "arjun.menon@technova.com"

# 1.
# # Print the company name in:uppercase, lowercase, title case
# print(company_name.upper())
# print(company_name.lower())
# print(company_name.title())

# # Find the total number of characters in employee name.
# print(len(employee_name))

# Replace "Analytics" with "Science" in department.
# print(department.replace("Data Analytics","Data Science"))

# Extract:first name, last name, using slicing

# print("first name:",employee_name[:5])
# print("last name:",employee_name[-5:])

# # Print first 5 characters from employee ID.
# print(employee_id[:5])

# # Check whether "Nova" exists in company name using membership operator.
# print("Nova" in company_name)

# # Create a professional message:
# # "Employee Arjun Menon works in Data Analytics department."
# # using concatenation.

# print("Employee "+employee_name+ " Works in " +department+ " department.")

# # Print email without domain name. Expected: arjun.menon

# print(email.split("@")[0])


# list
# Print: first skill, last skill

# print("first skill:",skills[0])
# print("last skill:",skills[-1])

# # Add "Machine Learning" to skills list.

# skills.append("Machine Learning")
# print(skills)

# Insert "Statistics" at second position.

# skills.insert(2,"Statistics")
# print(skills)

# # 12. Remove "Excel" from list.

# skills.remove("Excel")
# print(skills)

# # Sort skills alphabetically.
# skills.sort()
# print(skills)

# # Reverse the skills list.

# skills.reverse()
# print(skills)

# # 15. Find total number of skills.

# print(len(skills))

# # 16. Create another list:
# # tools = ["Git", "Jupyter Notebook"]
# # Merge it with skills list.

# tools = ["Git", "Jupyter Notebook"]
# skills.extend(tools)
# print(skills)


# # Check whether "SQL" exists in skills list.

# print("SQL" in skills)

# # Print skills from index 1 to 4 using slicing.
# print(skills[0:4])

# # tuple

# # Print all project details.
# print(project_details)

# # Print project status only.
# print(project_details[1])

# # Find total number of elements in project_details tuple.
# print(len(project_details))

# # Check whether "Completed" exists in tuple.
# print("Completed" in project_details)

# # Create another tuple:
# # project_manager = ("Rahul",)
# # Combine both tuples.

# project_manager = ("Rahul",)
# print(project_details + project_manager)

# #operator
# # 24.Calculate:
# # total_salary = monthly_salary + bonus
# total_salary = monthly_salary + bonus
# print(total_salary)

# # Calculate salary per working day.

# print(total_salary//working_days)

# # Calculate salary deduction for absent days.
# # Formula:
# # (monthly_salary / working_days) * absent_days

# print((monthly_salary//working_days)*absent_days)

# # Use assignment operator: Increase salary by 3000.

# print(monthly_salary+3000)

# # Check: monthly_salary > bonus

# print(monthly_salary > bonus)

# # Check identity operator:
# # skills is tools

# print(skills is tools)

# # Check logical operator:
# # monthly_salary > 40000 and bonus > 3000

# print(monthly_salary > 40000 and bonus > 3000)