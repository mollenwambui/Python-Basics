language="Python"
print(language)

#String Indexing -it starts from 0
print(language[0])
print(language[4])

# String Length
password="student"
print(len(password))

word="house"
print(len(word))

# upper() -converts text to uppercase
location="Nairobi"
print(location.upper())

# lower() -converts text to lowercase
school="LetsCode"
print(school.lower())

# title()-it capitalizes every word
full_name="john doe     "
print(full_name.title().strip())

# strip()-removes unnecessary whitespaces
name="        Brian         "
print(name.strip())

#replace()
text="I love JavaScript"
print(text.replace("JavaScript","Python"))

#String Concatenation-combining strings
#using the + 
greeting="Hello"
person="James"
print(greeting + " "+person)

#f-string
student_name="Jane Doe"
student_age=25
print(f"My name is {student_name} and I am {student_age} years old")

amount=1000
balance=4000
print(f"{amount} successfully sent, your new balance is {balance}. Amount you can transact in a day is 4999999")