import random
import time

questionlist = [
    {"question": "Ist das Wasser blau?", "answers": ["ja", "nein"], "correct": 0},
    {"question": "Welches Element hat die Abkürzung \'O\'?", "answers": ["Sauerstoff", "Wasserstoff", "Stickstoff"], "correct": 0},
    {"question": "Welches ist das kleinste Land der Welt?", "answers": ["Monaco", "Vatikanstadt", "San Marino"], "correct": 1},
    {"question": "In welcher Einheit wird elektrischer Widerstand gemessen?", "answers": ["Volt", "Ampere", "Ohm", "Watt"], "correct": 2},
    {"question": "Welche Farbe hat das Blut eines Oktopus?", "answers": ["Blau", "Rot", "Grün"], "correct": 0},
    {"question": "Welches Land ist bekannt für die Pyramiden?", "answers": ["Mexiko", "Ägypten", "Peru", "Indien"], "correct": 1},
    {"question": "Welcher Planet wird oft als \"Roter Planet\" bezeichnet?", "answers": ["Mars", "Venus", "Merkur", "Saturn", "Neptun"], "correct": 0},
    {"question": "Welches Tier verbirgt sich hinter dem Namen \'Dornfinger\'?", "answers": ["Spinne"], "correct": 0}
]
points = 0

def calculateResult(count, points):
    result = round(100 / count * points, 2)

    if result > 90:
        grade = "sehr gut"
    elif result > 80:
        grade = "gut"
    elif result > 65:
        grade = "befriedigend"
    elif result > 50:
        grade = "ausreichend"
    else:
        grade = "durchgefallen"

    return result, grade

name = input("Wie heißt du? ")
start_quiz = input(f"Hallo {name}!\nMöchtest du am Quiz teilnehmen? [1] ja oder [0] nein ")

if start_quiz == "1":
    print("\nStart des Quiz\n")
else:
    print("\nBye!\n")
    exit()

count = int(input(f"Wie viele Fragen (max. {len(questionlist)}) möchtest du gestellt bekommen? "))
questions_selected = random.sample(questionlist, count)

for i in range(count):
    print(questions_selected[i]["question"])

    if len(questions_selected[i]["answers"]) < 2:
        temp = input("Deine Antwort: ")
        if questions_selected[i]["answers"][0].lower() == temp.lower():
            temp = 0
    else:
        for j in range(len(questions_selected[i]["answers"])):
            print(f'[{j}] {questions_selected[i]["answers"][j]}')
    
        temp = int(input("Deine Antwort: "))
        print(f'Deine ausgewählte Antwort: {questions_selected[i]["answers"][temp]}')

    if questions_selected[i]["correct"] == temp:
        points += 1
        print(f"\nRichtig! Dein neuer Punktestand ist: {points}\n")
    else:
        print(f"\nFalsch!\n")

    time.sleep(2)

    result = list(calculateResult(count, points))

print(f"Vielen Dank für deine Teilnahme. Du hast {points} von {count} Fragen richtig beantwortet.\nDas entspricht {result[0]}% oder dem Ergebnis {result[1]}.")
