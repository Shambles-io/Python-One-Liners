employees = {'Mike': 100000,
             'Jenna': 86000,
             'Billy': 0,
             'Lisa': 500,
             'Olive': 250000}

top_earners = []
for key,val in employees.items():
    if val >= 100000:
        top_earners.append((key,val))

top_earners_new = [(key,val) for key,val in employees.items() if val >= 100000]

print(top_earners)
print("####################\n")
print(top_earners_new)
print("####################\n")


print("Iterates through (0,1,2,3) and multiplies each element by 2")
list_of_multiples = [x * 2 for x in range(4)]
print(list_of_multiples)
print("####################\n")

print("Create new tuple from the context variables x and y")
list_of_tuples = [(x,y) for x in range(3) for y in range(3)]
print(list_of_tuples)
print("####################\n")

print("Iterates through each item and makes it lowercase")
list_of_words = [x.lower() for x in ["I", "AM", "NOT", "SHOUTING"]]
print(list_of_words)
print("####################\n")

print("Iterate through items from 0..9, and square only the odd values")
list_of_squares = [x ** 2 for x in range(10) if x % 2 != 0]
print(list_of_squares)
print("####################\n")


text = '''
This is a multi-line string. It can contain multiple lines of text. The
point of the below code will be creating a list of lists of strings, where 
each string is a word with more than three characters.
'''
list_of_lists = [[x for x in line.split() if len(x) > 3] for line in text.split('\n')]
print(list_of_lists)
print("####################\n")
