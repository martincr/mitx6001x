# Exercise: guess my number

numGuesses = 0
low = 0
high = 100
ans = int((high + low)/2)
guessed = False

print("Please think of a number between 0 and 100!")

# Conditional loop: 
while guessed == False:
    
    # Print the bisectional search, current guess.
    # print('low = ' + str(low) + ' high = ' + str(high) + ' ans = ' + str(ans))
    numGuesses += 1

    # Print the guess, and ask if correct, low, or high?
    print("Is your secret number " + str(ans) + "?")
    guess = input("Enter 'h' to indicate the guess is too high. Enter 'l' to indicate the guess is too low. Enter 'c' to indicate I guessed correctly. ")

    # If the guess is too high then perform the bisectional search to target the lower half.
    if guess == "h":
        high = ans
    # Otherwise, if the guess is too low then perform the bisectional search to target the higher half.
    elif guess == "l":
        low = ans
    # # If correct, print the message, answer, and stop the program.
    elif guess == "c":
        print("Game over. Your secret number was: " + str(ans))
        guessed = True
        pass
    # Otherwise, do nothing.
    else:
        print("That's not an answer. Enter 'h' to indicate the guess is too high. Enter 'l' to indicate the guess is too low. Enter 'c' to indicate I guessed correctly. ")
        pass

    # Reset the bisectional search focus.
    ans = int((high + low)/2.0)
    # print(ans)

# End While loop