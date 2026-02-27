# QUESTION 1

import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# go through the list by index so we can modify in place
for i in range(len(random_numbers)):
    if random_numbers[i] > 80:
        # replace with its negative value
        random_numbers[i] = -random_numbers[i]
    elif random_numbers[i] < 40:
        # sum of digits, convert to string, loop through each character
        digit_sum = 0
        for ch in str(random_numbers[i]):
            digit_sum = digit_sum + int(ch)
        random_numbers[i] = digit_sum

print(random_numbers)


# QUESTION 2

def is_leap_year(year):
    # Leap year rule:
    # divisible by 4, except centuries not divisible by 400
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def days_since_birthday(birthday_str):
    """
    birthday_str: "DD-MM-YYYY"
    Returns how many days have passed since the birthday,
    counting only whole years between birth year and current year
    (excluding birth year and current year entirely).
    """

    # We need the current year, so we ask for today's date in the same format
    today_str = input("Enter today's date in the following format or else it wont work and will count as 0 days (DD-MM-YYYY): ")

    birth_year = int(birthday_str.split("-")[2])
    current_year = int(today_str.split("-")[2])

    start_year = birth_year + 1
    end_year = current_year - 1

    # If there are no full years in between
    if end_year < start_year:
        return 0

    days = 0
    for y in range(start_year, end_year + 1):
        if is_leap_year(y):
            days += 366
        else:
            days += 365

    return days

print(days_since_birthday("21-12-2005"))


# QUESTION 3

print(2+3*6/2)


# QUESTION 4

a = 16
a = a // 2
print(a**2)

a = a + 11
print(a+1)

a = a - 3


# QUESTION 5

def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False

# QUESTION 6

# This is a mutable list meaning we can change it in place
my_list = [1, 2, 3]
my_list[0] = 99
print(my_list)  # this will print [99, 2, 3] so i have modified the original list

# this is an immutable list, so we cant change it
my_string = "hello"
# my_string[0] = "H"  this gives me an error if i urn it

# instead we have to create a new string
my_string = "H" + my_string[1:]
print(my_string)  # this is a new string, not the old one modified it would print "Hello" instead of "hello"


# QUESTION 7
def is_valid_url(url):
    """
    Checks if the passed parameter is a valid URL
    :param url: string
    :return: True if valid, False if not
    """
    # it must be a string
    if type(url) != str:
        return False

    # no spaces are allowed in a URL
    if " " in url:
        return False

    # it must start with http:// or https://
    if url[:7] == "http://":
        rest = url[7:]
    elif url[:8] == "https://":
        rest = url[8:]
    else:
        return False

    # part after the protocol must not be empty or not ok
    if len(rest) == 0:
        return False

    # you have to contain a dot (for the domain extension like .com .org)
    if "." not in rest:
        return False

    # the domain cannot start or end with a dot
    if rest[0] == "." or rest[-1] == ".":
        return False

    # have to something before and after every dot
    parts = rest.split(".")
    for part in parts:
        if len(part) == 0:
            return False

    return True

# QUESTION 8
def longest_word_ending_al(filename):
    """
    Finds the longest word ending with 'al' in a text file
    :param filename: string, name of the text file
    :return: string, the longest word ending with 'al'
    """
    longest = ""
    special_chars = ".,?!:;'\"()\n"

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            # clean punctuation from the line
            for c in special_chars:
                line = line.replace(c, "")
            # break the line into words
            words = line.split(" ")
            for word in words:
                # skip empty strings
                if len(word) == 0:
                    continue
                # check if word ends with "al"
                if word[-2:] == "al" and len(word) > len(longest):
                    longest = word

    return longest


result = longest_word_ending_al("book.txt")
print(f"The longest word ending with 'al': {result}")


# QUESTION 9

import datetime

a = 7
b = 2
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "xyz" * (c // 3)
print(d)