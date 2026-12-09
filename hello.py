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
def top_words(filename):
    try:
        with open(filename, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
            print (f"Ошибка: файл '{filename}' не найден. Проверьте имя и путь." )
            return None
    words = text.lower().split()
    count_words = {}
    for word in words:
        clean_word = word.strip(",.!")
        if clean_word in count_words:
            count_words[clean_word] += 1
        else:
            count_words[clean_word] = 1
    return sorted(count_words.items(), key = lambda pair: pair[1], reverse=True)[:3]

scores = {"Аня": 82, "Олег": 95, "Ира": 70, "Макс": 88}

def get_score(pair):
    return pair[1]

def Sorted_scores(results):
    sorted_results =  sorted(results.items(), key = get_score)
    best_results = sorted(results.items(), key = get_score, reverse= True)[:2]
    return(sorted_results , best_results)

def average_number(numbers):
    result = 0
    if len(numbers)  == 0:
        return None
    else: pass
    for i in numbers:
        result += i
    return result / len(numbers)

def longest_word(text):
    words = text.split()
    top_word = ""
    for i in words:
        if (len(i) > len(top_word)):
            top_word = i
    return top_word

def count_by_length(words):
    result = {}
    for i in words:
        if len(i) in result:
            result[len(i)] += 1
        else: result[len(i)] = 1
    return result

def most_common_letter(text):
    chars = {}
    for i in text:
        if i not in chars:
            chars[i] = 1
        else: chars[i] += 1
    sorted_pairs =  sorted(chars.items(), key = lambda pair: pair[1], reverse=True)
    return sorted_pairs[0][0]

def reverse_words(text):
    reverse = text.split()[::-1]
    return reverse

class rectangle:
    def __init__(self , width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.height * self.width

    def perimetr(self):
        return 2*self.width + 2 * self.height

class Player:
    def __init__(self, name, hp = 100):
        self.name = name
        self.hp = hp

    def is_alive(self):
        return (self.hp > 0)
    
    def take_damage(self, amount):
            self.hp = max(0 , self.hp -amount)

    def heal(self, amount):
            self.hp = min(100, self.hp + amount)

 # print (reverse_words("One two three four"))
print (most_common_letter("aafggsagabbbbbbbaga"))
 # player = player("John")
 # player.take_damage(10)
 # print (player.hp, player.is_alive())

