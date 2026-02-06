print("Вибери фігуру:")
print("е - фігура 1")
print("ж - фігура 2")
print("з - фігура 3")
print("и - фігура 4")
print("к - фігура 5")
print("а - фігура 6")
print("б - фігура 7")
print("в - фігура 8")
print("г - фігура 9")
print("д - фігура 10")

choice = input("Введи букву: ")

if choice == "е":
    print("\nФігура е:")
    for i in range(5):
        for j in range(5):
            if j == i or j == 4 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "ж":
    print("\nФігура ж:")
    for i in range(5):
        for j in range(5):
            if j < 5 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "з":
    print("\nФігура з:")
    for i in range(5):
        for j in range(5):
            if j <= i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "и":
    print("\nФігура и:")
    for i in range(5):
        for j in range(5):
            if j >= 4 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "к":
    print("\nФігура к:")
    for i in range(5):
        for j in range(5):
            if j >= i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "а":
    print("\nФігура а:")
    for i in range(5):
        for j in range(5):
            if j < i + 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "б":
    print("\nФігура б:")
    for i in range(5):
        for j in range(5):
            if j < 5 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "в":
    print("\nФігура в:")
    for i in range(5):
        for j in range(5):
            if j == i or j == 4 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "г":
    print("\nФігура г:")
    for i in range(5):
        for j in range(5):
            if j >= 2 - i and j <= 2 + i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

elif choice == "д":
    print("\nФігура д:")
    for i in range(5):
        for j in range(5):
            if j == i or j == 4 - i:
                print("*", end="")
            else:
                print(" ", end="")
        print()

else:
    print("Невірна фігура")
