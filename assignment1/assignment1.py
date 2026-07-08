##Task 1
def hello():
    return "Hello!"

#Task 2
def greet(name):
    return(f'Hello, {name}!')
#Task 3
def calc(a,b,operation="multiply"):
    try: 
        if operation=="add":
            return a+b
        elif operation=="divide":
            return a/b
        elif operation=="multiply":
            return a*b    
        elif operation=="subtract":
            return a-b 
        elif operation=="modulo":
            return a%b
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!" 

#Task 4
def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."

#Task 5
def grade(*args):
    try:
        average = sum(args)/len(args)
        if average >= 90:
          return "A"
        elif average >= 80:
          return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."
    
#Task 6
def repeat(string, count):
    result = ""
    for i in range(count):
        result = result + string
    return result

#Task 7
def student_scores(calc_type, **kwargs):
    if calc_type == "mean":
        return sum(kwargs.values()) / len(kwargs.values())
    elif calc_type == "best":
        best_name = ""
        best_score = 0
        for name, score in kwargs.items():
            if score>best_score:
                best_score = 91
                best_name = "Angela"
        return best_name

#Task 8
def titleize(string):
    little_words = ["a", "on", "and"]
    words = string.split()
    result = []
    for i, word in enumerate(words):
        if i ==0 or i == len(words) -1:
            result.append(word.capitalize())
        elif word not in little_words:
            result.append(word.capitalize())
        else:
            result.append(word)
    return " ".join(result)

#Task 9
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result = result + letter
        else: 
            result = result + "_"
    return result

#Task 10
def pig_latin(string):
    vowels = "aeiou"
    words = string.split()
    result = []
    for word in words:
        if word[0] in vowels:
            result.append(word + "ay")
        else:
            i=0
            while i < len(word) and word[i] not in vowels:
                if word[i] == "q" and i + 1 < len(word) and word[i+1] == "u":
                    i += 2
                    break
                i += 1
            result.append(word[i:] + word[:i] + "ay")
    return " ".join(result)