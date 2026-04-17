
 
#الاسم -صفاء يحيى قاسم عزيز 
#A2 كروب 
#المرحله الاولى

import random

names = ["safaa","cyber","iraq","admen"]
years = ["2004","2001","2003","2005"]
symbols = ["@","!","&","#","_"]

with open("safaa_passwords.txt", "w") as f:

 for i in range (100000):
    n= random .choice(names)
    y= random .choice(years)
    s= random .choice(symbols)

    f.write(n + y + s + "\n")
    