# regula expression

# 1 introduction regular expression
# 2 importing re module

import re
# 1
# text = "Helloe world"
# print(re.search(r"world",text))      #  Finds the first match anywhere in the string. Returns a match object if found, else 
#  Returns a match object if found, 

# 2
# text ="Helloe world"
# print(re.match(r"Hello",text))
                                    
# print(re.match(r"world",text))          # Checks only at the beginning of the string.
#  Returns a match object if match found at start

# 3
# text ="i have 2 apples and 5 oranges."
# print(re.findall(r"\d+",text))

# text ="the price is 45 dollars,30 cents,and 50 rupees."
# print(re.findall(r"\d+",text))


#  Returns a list of all matches (not match objects).
#  Useful for extracting numbers, words, etc.

# 4
# text = "I have 2 apples and 5 oranges."
# for match in re.finditer(r"\d+", text):
#  print(match.group(), "at", match.start())

#  Returns an iterator of match objects. More powerful than 
# findall (gives positions + details).

# 5
# text ="hello 123,welocom 456!"
# print(re.sub("r\d+","number",text))

#  Replaces all matches of the pattern with 
# Useful for cleaning or masking data.

# 6
# text ="apple,orange;banana,grape"
# print(re.split(r"[;,]",text))

#  Splits string wherever the pattern is found.
#  Similar to  but with regex power.

# grouping & capturing



 










