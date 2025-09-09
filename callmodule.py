import module           
print(module.greet("john"))      #import module name

# from module import function name
from module import greet
print(greet("john"))

#aliasing
import module as saifu
print(saifu.greet("john"))

import numpy
# built module in math,os,sys,json
import math
print(math.factorial(5))

from math import factorial
print(factorial(5))

import os
print(os.name)

#modules
# a file containing python code

# library
# collection of modules

# popular std python librabries
# 1.math


# 2.date and time
from datetime import datetime
now=datetime.now()
print(now)

# 3.os
# way of interfacing with operating system
# creating and removing filesfrom os

import os
current_dir=os.getcwd()
print(current_dir)

# 4.sys
# to get system specific parameter and functions
import sys
print(sys.version)

# 5.json
# json stds for javascript object notation
# It is a lightweight, text-based data interchange format used to transmit data between a server and a web application or between two different web applications, and is based on a subset of the JavaScript programming language.

import json
date='{"name":"saifu"}'
parsed_date=json.loads(date)
print(parsed_date)

