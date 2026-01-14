# Highly secure password generator
import random
import string
def generate_password():
    is_running = True
    while is_running:
        user_input1 = input("Would you like to generate a highly secure password or a simple password (secure, simple or q to quit): ").lower()
        if user_input1 == "secure":
            chars = " " + string.ascii_letters + string.digits + string.punctuation
            chars = list(chars)
            key = chars.copy()
            random.shuffle(key)
            user_input2 = int(input("What length would you like your password to be?: "))
            if user_input2 == 12:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
            elif user_input2 == 10:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
            elif user_input2 == 8:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
            elif user_input2 == 6:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
            elif user_input2 == 4:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
            else:
                password = "".join(key[:user_input2])
                print(f"Your password is : {password}")
        elif user_input1 == "simple":

            user_input_length = int(input("What length would you like your password to be? (12 , 10 , 8): "))
            if user_input_length == 8:
                user_input3 = input("Please enter your name: ").lower()
                if "a" or "e" or "i" or "o" or "u" in user_input3:
                    password1 = user_input3.replace("a", "1")
                    password2 = password1.replace("e", "5")
                    password3 = password2.replace("i", "9")
                    password4 = password3.replace("o", "2")
                    password5 = password4.replace("u", "4")
                    if len(password5) < 8:
                        password6 = password5.ljust(8, '4')
                        print(f"Your password is : {password6}")
                    elif len(password5) == 8:
                        print(f"Your password is : {password5}")
                    elif len(password5) > 8:
                        password7 = password5[:8]
                        print(f"Your password is : {password7}")
            elif user_input_length == 12:
                user_input3 = input("Please enter your name: ").lower()
                if "a" or "e" or "i" or "o" or "u" in user_input3:
                    password1 = user_input3.replace("a", "1")
                    password2 = password1.replace("e", "5")
                    password3 = password2.replace("i", "9")
                    password4 = password3.replace("o", "2")
                    password5 = password4.replace("u", "4")
                    if len(password5) < 12:
                        password6 = password5.ljust(12, '2')
                        print(f"Your password is : {password6}")
                    elif len(password5) == 12:
                        print(f"Your password is : {password5}")
                    elif len(password5) > 12:
                        password7 = password5[:12]
                        print(f"Your password is : {password7}")
            elif user_input_length == 10:
                user_input3 = input("Please enter your name: ").lower()
                if "a" or "e" or "i" or "o" or "u" in user_input3:
                    password1 = user_input3.replace("a", "1")
                    password2 = password1.replace("e", "5")
                    password3 = password2.replace("i", "9")
                    password4 = password3.replace("o", "2")
                    password5 = password4.replace("u", "4")
                    if len(password5) < 10:
                        password6 = password5.ljust(10, '3')
                        print(f"Your password is : {password6}")
                    elif len(password5) == 10:
                        print(f"Your password is : {password5}")
                    elif len(password5) > 10:
                        password7 = password5[:10]
                        print(f"Your password is : {password7}")
        elif user_input1 == "q":
            print("Thank you for using this program! Goodbye!")
            is_running = False

        else:
            print("Invalid input.")
generate_password()