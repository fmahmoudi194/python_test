#
age = 20
height = 180
is_student = True
print(type(age))
print(type(height))
print(type(is_student))
#
print(35 % 5 )
print(2 ** 8)
print(15>20)
#
full_name = "faisal mahmoudi"
print(full_name[:6])
print(full_name.upper())
print(full_name.lower().count("a"))
#
print(f"hello,my name is {full_name} and i am {age} years old.")
#
fruits = ["apple","banana","mango","pineapple","pomegranet"]
fruits.append("cherry")
fruits[1] = "peach"
fruits.pop()
print(fruits)


location = ("herat","afghanistan","2milion")
city,country,population = location
print(city)
print(country)
print(population)
#

student = {
    "name": "Sara",
    "age": 20,
    "grade": "A"}
print(student["grade"])
student["age"]= 22
student["major"] = "It"
for key,Value in student.items():
    print(f"{key}:{Value}")

a = {1,2,3,4}
b = {3,4,5,6}
print(a|b)
print(a & b)
print(a - b)
duplicates = [1,1,2,3,3,4,4]
unique = set(duplicates)
print(unique)
# Function
def find_even(numbers):
    for num in numbers:
        if num % 2 == 0:
            return num
    return None

print(find_even([1, 3, 5, 7]))  
print(find_even([1, 3, 4, 7]))  

num_str = "123"
converted_int = int(num_str)

num_int = 99
converted_str = str(num_int)

print(converted_int, type(converted_int))  
print(converted_str, type(converted_str)) 



sentence = input("Give me a sentence")
words = sentence.split()
unique_words = set (words)
print("کلمات یکتا:")
for word in unique_words:
    print(word)