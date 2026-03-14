import random

print("=" * 40)
print("FOOTBALL QUIZ".center(40))
print("=" * 40)

#Variables

number = 1
points = 0
fake_int = r"8q3r7DiBQONfyi_aUMdDukcEHU8[V2Jk|,W':xujQ\Y4f~QMx)2.`.lqDyrw<<\[~X&Ksk%""gPqw_D#|-)='WI'f9-%IW<Rh;l4"

#answer2 is always an integer

def trivia(question, answer1, answer2, answer3, show):
    global points
    global number
    print("Question number", number)
    number += 1
    i = 0
    while True:
        i += 1
        if i == 4:
            print("Question Failed")
            print(f"The answer was {show}")
            break
        print(f"Attempt {i}")
        guess = input(question + " ").lower().strip()
        try:
            quess = int(guess)
        except:
            quess = guess
        if answer2 == quess or guess == answer1 or guess in answer3:
            print(f"{guess} is CORRECT!")
            points += 1
            break
        else:
            print(f"{guess} is INCORRECT!")
        
        print("")
    
    print("")
    if points != 1:
        print("You have", points, "points")
    else:
        print("You have", points, "point")
    print("")

trivia("How many Ballon d'Ors does Messi have?", "eight", 8, "8", "8 Ballon d'Ors")
trivia("What year was FC Barcelona founded?", "eighteen ninety nine", 1899, "1899", "1899")
trivia("How many Champions Leagues has Messi won?", "four", 4, "4", "4 Champions Leagues")
trivia("How many La Liga titles has Barcelona won?", "twenty seven", 27, "27", "27 La Liga titles")
trivia("What number did Ronaldinho wear at Barcelona?", "ten", 10, "10", "Number 10")
trivia("How old was Messi when he debuted for Barcelona?", "sixteen", 16, "16", "16 years old")
trivia("How many Champions Leagues has Real Madrid won?", "fifteen", 15, "15", "15 Champions Leagues")
trivia("What year did Spain win their first World Cup?", "two thousand ten", 2010, "2010", "2010 in South Africa")
trivia("How many World Cups has Brazil won?", "five", 5, "5", "5 World Cups")
trivia("What is the capacity of the Camp Nou?", "ninety nine thousand", 99354, "99354", "99,354")
trivia("How many goals did Messi score in the 2011-12 La Liga season?", "fifty", 50, "50", "50 goals")
trivia("What year did Pep Guardiola become Barcelona manager?", "two thousand eight", 2008, "2008", "2008")
trivia("How many times has Barcelona won the treble?", "two", 2, "2", "2 times (1009 and 2015)")
trivia("What shirt number does Pedri wear at Barcelona?", "eight", 8, "8", "Number 8")
trivia("How many Copa del Rey titles has Barcelona won?", "thirty one", 31, "31", "31 Copa del Reys")
trivia("What year did Neymar leave Barcelona?", "two thousand seventeen", 2017, "2017", "2017 to PSG")
trivia("How many goals did Ronaldo score for Real Madrid in total?", "four hundred fifty", 450, "450", "450 goals")
trivia("What year did Messi leave Barcelona?", "two thousand twenty one", 2021, "2021", "2021")
trivia("How many times has Messi won La Liga?", "ten", 10, "10", "10 La Liga titles")
trivia("What year was the Champions League rebranded from the European Cup?", "nineteen ninety two", 1992, "1992", "1992")
