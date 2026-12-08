from vigenere import encrypt, decrypt


def main():
    while True:
        print("\n1) Encrypt  2) Decrypt  0) Exit")
        choice = input("> ").strip()
        if choice == "0":
            break
        if choice not in ("1", "2"):
            continue
        key = input("Key: ")
        text = input("Text: ")
        try:
            func = encrypt if choice == "1" else decrypt
            print("Result:", func(text, key))
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()