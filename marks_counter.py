#!/usr/bin/env python
# coding: utf-8

# In[1]:


marks=float(input("Enter your overall 10th percentage:- "))
if marks<=100 and marks>=75:
    print("Distinction")
elif marks<75 and marks>=60:
    print("First Class")
elif marks<60 and marks>=50:
    print("Second Class")
elif marks<50 and marks>=33:
    print("Pass")
elif marks<33:
    print("Fail")
else:
    print("ERROR")

