# Write your code here.

# Task 1: Hello

def hello():
    return "Hello!"

# Task 2: Greet

def greet(name):
    return f"Hello, {name}!"


# Task 3: Calculator

def calc(a, b, operation="multiply"):
    try:
        match operation:
            case "add":
                return a + b
            case "subtract":
                return a - b
            case "multiply":
                return a * b
            case "divide":
                return a / b
            case "modulo":
                return a % b
            case "int_divide":
                return a // b
            case "power":
                return a ** b
            case _:
                return "Invalid operation."
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"


# Task 4: Data Type Conversion

def data_type_conversion(value, data_type):
    try:
        match data_type:
            case "float":
                return float(value)
            case "int":
                return int(value)
            case "str":
                return str(value)
            case _:
                return f"You can't convert {value} into a {data_type}."
    except (ValueError, TypeError):
        return f"You can't convert {value} into a {data_type}."


# Task 5: Grade

def grade(*args):
    try:
        average = sum(args) / len(args)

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

    except Exception:
        return "Invalid data was provided."


# Task 6: Repeat

def repeat(text, count):
    result = ""

    for _ in range(count):
        result += text

    return result


# Task 7: Student Scores

def student_scores(option, **kwargs):

    if option == "best":
        return max(kwargs, key=kwargs.get)

    elif option == "mean":
        return sum(kwargs.values()) / len(kwargs)

    return None


# Task 8: Titleize

def titleize(title):

    little_words = {
        "a", "an", "the", "of",
        "and", "is", "in", "on"
    }

    words = title.split()

    for i, word in enumerate(words):

        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()

        elif word.lower() in little_words:
            words[i] = word.lower()

        else:
            words[i] = word.capitalize()

    return " ".join(words)



# Task 9: Hangman

def hangman(secret, guess):

    result = ""

    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"

    return result


# Task 10: Pig Latin

def pig_latin(sentence):

    vowels = "aeiou"

    words = sentence.split()

    pig_words = []

    for word in words:

        if word[0] in vowels:
            pig_words.append(word + "ay")
            continue

        index = 0

        while index < len(word):

            if word[index] in vowels:
                break

            if word[index:index + 2] == "qu":
                index += 2
                break

            index += 1

        pig_words.append(word[index:] + word[:index] + "ay")

    return " ".join(pig_words)

