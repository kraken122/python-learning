
def find_biggest(numbers):
    if len(numbers) == 0:
        return None
    else:
        biggest = numbers[0]
    for i in numbers:
        if i > biggest:
            biggest = i
    return biggest

def count_even(numbers):
    if len(numbers) == 0:
        return 0
    else:
        even = 0
        for i in numbers:
            if i%2 == 0:
                even+=1
    return even

def count_vowels(text):
    text = text.lower()
    count = 0
    vowels = "аеёиоуыэюяaeiou"
    for i in text:
        if i in vowels:
            count += 1

    return count


def reverse_string(text):
    reverse_text = ""
    index = len(text)- 1
    while index >= 0:
        reverse_text += text[index]
        index -= 1
    return reverse_text
def is_palindrome(text):
    text = text.lower()  
    return text == reverse_string(text)

def count_letters(text):
    letters = {}
    for char in text: 
        if char in letters:
            letters[char] += 1
        else:
            letters[char] = 1
    return letters

def Fizz_Buzz():
    result = []
    for count in range(1,31):
        if(count % 15 == 0):
            result.append("FizzBuzz")
        elif(count % 3 == 0):
            result.append ("Fizz")
        elif(count % 5 == 0):
            result.append("Buzz")
        else:
            result.append(count)
    return result         



print(count_vowels("ooaoavavаеееее"))