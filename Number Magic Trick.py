#guess the secret number 

Tag_Line =(  """
+================================+
| Welcome to my game, muggle!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
| *Hint- its btw -999 to 999     |
+================================+
""")

print(Tag_Line)

secret_number = 777
gNum =int(input(" what's your guess, Muggle!? :  "))

while (gNum != secret_number):
    print(" ha ha! You're stuck in my loop! " )
    gNum =int(input("Guess again, muggle!: "))
    
print("Well done, muggle! You are free now.")
        
 #End of the game    