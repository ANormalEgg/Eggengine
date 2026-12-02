#------------------------------------------
#-----Bulls and Cows-----------------------
#------------------------------------------
#-----Created by Dan-----------------------
#------------------------------------------
#------------------------------------------

def bull_cow():
  loop = True
  while loop:
    print("Bulls and Cows, \nHow to play: If you guess a number and a digit matches their digit but is in the wrong position, then it is 1 Cow. If there is a digit that is in the number and in the right position, it is 1 Bull. Try to guess their number in the least number of guesses using those clues")
    import random
    number_you_have_to_guess = str(random.randint(1000,9999))
    playing = True
    while playing:
      user_guess = int(input("Enter your guess: "))
      user_guess_copy = str(user_guess)
      cow = 0
      bull = 0
      if user_guess > 9999 or user_guess < 1000:
        print("Out of range. Try again")
        print(user_guess)
      else:
        for i in range(4):
          if user_guess_copy[i] in number_you_have_to_guess:
            cow += 1
            if user_guess_copy[i] == number_you_have_to_guess[i]:
              bull += 1
              cow -= 1
        if bull == 4:
          print("Well Done!")
          break
        print(f"Cows: {cow}, Bull: {bull}")
    
    print("You got it right!")
    q = input("Do you want to play again?")
    if q == "yes":
      pass
    else:
      break
