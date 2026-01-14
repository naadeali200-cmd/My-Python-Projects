# Hangman
animals = ('giraffe', 'cat', 'lion', 'tiger', 'rabbit', 'whale', 'dolphin', 'dog', 'elephant', 'snake',
         'spider', 'shark', 'penguin', 'zebra', 'camel', 'monkey', 'horse', 'chicken', 'panda', 'koala',
         'eagle', 'wolf', 'otter', 'lizard', 'raccoon', 'leopard', 'chimpanzee', 'kangaroo', 'hippopotamus',
         'rhinoceros', 'crocodile', 'alligator', 'butterfly', 'ostrich', 'platypus', 'wombat', 'badger')
fruits = ("apple", "banana", "orange", "grape", "strawberry", "mango",
         "pineapple", "watermelon", "cherry", "papaya", "peach",
         "lemon", "lime", "kiwi", "blueberry", "raspberry", "cantaloupe")
countries = ("Afghanistan", "Albania",
         "Algeria", "Andorra", "Angola", "Antigua and Barbuda",
         "Argentina", "Armenia", "Australia", "Austria", "Azerbaijan", "Bahamas",
         "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin",
         "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei",
            "Bulgaria", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon",
            "Canada", "Central African Republic", "Chad", "Chile", "China", "Colombia",
            "Comoros", "Congo", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic",
            "Denmark", "Djibouti", "Dominica", "Dominican Republic", "East Timor", "Ecuador",
            "Egypt", "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini",
            "Ethiopia", "Fiji", "Finland", "France", "Gabon", "Gambia", "Georgia", "Germany",
            "Ghana", "Greece", "Grenada", "Guatemala", "Guinea", "Guinea-Bissau", "Guyana",
            "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq",
            "Ireland", "Israel", "Italy", "Ivory Coast", "Jamaica", "Japan", "Jordan",
            "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos", "Latvia",
            "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania",
            "Luxembourg", "Madagascar", "Malawi", "Malaysia", "Maldives", "Mali", "Malta",
            "Marshall Islands", "Mauritania", "Mauritius", "Mexico", "Micronesia", "Moldova",
            "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia",
            "Nauru", "Nepal", "Netherlands", "New Zealand", "Nicaragua", "Niger", "Nigeria",
            "North Korea", "North Macedonia", "Norway", "Oman", "Pakistan", "Palau",
            "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines",
            "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "Saint Kitts and Nevis",
            "Saint Lucia", "Saint Vincent and the Grenadines", "Samoa", "San Marino",
            "Sao Tome and Principe", "Saudi Arabia", "Senegal", "Serbia", "Seychelles",
            "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands", "Somalia",
            "South Africa", "South Korea", "South Sudan", "Spain", "Sri Lanka", "Sudan",
            "Suriname", "Sweden", "Switzerland", "Syria", "Taiwan", "Tajikistan", "Tanzania",
            "Thailand", "Togo", "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey",
            "Turkmenistan", "Tuvalu", "Uganda", "Ukraine", "United Arab Emirates",
            "United Kingdom", "United States", "Uruguay", "Uzbekistan", "Vanuatu",
            "Vatican City", "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe"
)
import random
print("Welcome to a PYTHON Hangman game.")

hangman_art = {0 : ("   ",
                    "   ",
                    "   "),
               1 : (" o ",
                    "   ",
                    "   "),
               2 : (" o ",
                    " | ",
                    "   "),
               3 : (" o ",
                    "/| ",
                    "   "),
               4 : (" o ",
                    "/|\\",
                    "   "),
               5 : (" o ",
                    "/|\\ ",
                    "/  "),
               6 : (" o ",
                    "/|\\",
                    "/ \\"),}

def display_man(wrong_guesses):
    print("********************")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("********************")

def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(" ".join(answer))

def main():
    categories = [fruits, animals, countries]
    category = random.choice(categories)
    answer = random.choice(category)
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        if answer in animals:
            print("Hint : ANIMAL")
        elif answer in fruits:
            print("Hint : FRUIT")
        elif answer in countries:
            print("Hint : COUNTRY")
        guess = input("Guess a letter: ").lower()


        if len(guess) != 1 or guess.isalpha() == False:
            print("Invalid input.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.add(guess)



        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU WIN!")
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            print("YOU LOSE!")
            print(f"The correct answer was {answer.upper()}")
            is_running = False


if __name__ == "__main__":
    main()