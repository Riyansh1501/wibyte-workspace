import random

n = random.randint(1,100)


print("i slected a number between 1 and a 100")

tries = 0


done = false
while not done:
    guess = int(input("guess my number"))
  tries = tries + 1

  if guess < n
    print("too big")
  if guess > n
    print("too small")
  if guess = n
    print("nice u got it correct")

print()
print()

done = false

print("now you pick a number between 1 and 100")
print("(press enter when ready)")
input()

guess = 0
tries = 0
guess-step = 10;
previ-answer = "1"

while not done:
    answer = input("is it"+str(guess)+"?(y = yes,s = smaller,b = bigger)")
    tries = tries + 1


    if tries > 1: 
      if answer = previ-answer:
        guess-step = guess-step - 1
      
    previ-answer = answer
  
    if answer.lower() == 's':
        guess = guess - guess-step
    
    if answer.lower() == 'l':
        guess = guess + guess-step
    
    if answer.lower() == 'y':
      print('LETS GOOOO, I got it.')
      print('I took ', tries, 'attempts to guess it.')
      done = True