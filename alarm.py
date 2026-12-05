import sys

# Sprawdzamy, czy podano dokładnie 1 argument (nazwa skryptu to sys.argv[0], więc argument to sys.argv[1])
if len(sys.argv) != 2:
    print("Błąd: nieprawidłowa liczba argumentów.", file=sys.stderr)
    sys.exit(2)

argument = sys.argv[1]

# Sprawdzamy, czy argument składa się wyłącznie z cyfr (odrzuca litery, znaki minus czy kropki)
if not argument.isdigit():
    print("Błąd: argument musi składać się z samych cyfr 0-9.", file=sys.stderr)
    sys.exit(2)

liczba = int(argument)

if liczba < 5:
    print("OK")
    sys.exit(0)
else:
    print("ALARM")
    sys.exit(1)
