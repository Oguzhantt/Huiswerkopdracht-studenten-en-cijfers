student_cijfers = [
    ("Oguzhan", 8),
    ("Ilayda", 10),
    ("Eren", 6.5),
    ("Ela", 7),
    ("Bella", 9.8)
]

for naam, cijfer in student_cijfers:
    print(f"- {naam}: {cijfer}")

totaal = 0
for _, cijfer in student_cijfers:
    totaal += cijfer

gemiddelde = totaal / len(student_cijfers)
print(f"Gemiddelde cijfer: {gemiddelde:.2f}")

gesorteerd = sorted(student_cijfers, key=lambda x: x[1])

hoogste_naam, hoogste_cijfer = gesorteerd[-1]
print(f"\n Student met het hoogste cijfer: {hoogste_naam} ({hoogste_cijfer})")


