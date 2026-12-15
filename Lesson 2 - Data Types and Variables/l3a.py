sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[:10])
print(sentence[-10:])
new_sentence = sentence.replace("interesting", "powerful")
print(new_sentence)
print(new_sentence.upper())
print(new_sentence.lower())

name = input("What is your name: ")
surname = input("What is your surname: ") 
age = int(input("What is your age: "))
city = input("What city are you from: ")
favorite_language = input("What is your favorite programming language: ")
hobby = input("What is your hobby: ")

print("=" * 10 + " MY PROFILE " + "=" * 10)

print()
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print()

print("=" * 32)
