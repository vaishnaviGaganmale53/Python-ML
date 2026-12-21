# 1. Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a

# Output: Vowel


def CheckVowelOrConsonant(ch):
    if len(ch) != 1 or not ch.isalpha():
        print("Please enter a single alphabet character")
        return

    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

def main():
    ch = input("Enter a character: ").strip()
    CheckVowelOrConsonant(ch)

if __name__ == "__main__":
    main()