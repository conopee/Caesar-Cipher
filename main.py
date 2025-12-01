from art import logo


def encrypt(text, shift):
    cipher_text = ""
    for char in text:
        if char.isalpha():
            if char.islower():
                start = ord("a")
            else:
                start = ord("A")
            cipher_text += chr((ord(char) - start + shift) % 26 + start)
        else:
            cipher_text += char
    return cipher_text


def main():
    print(logo)

    should_continue = True
    while should_continue:
        direction = input(
            "Type 'encode' to encrypt, type 'decode' to decrypt:\n"
        ).lower()
        text = input("Enter your message: ")
        try:
            shift = int(input("Enter the shift (number): "))
        except ValueError:
            print("Invalid shift value. Please enter a number.")
            continue
        print(f"You've entered '{text}' with shift {shift}.")

        if direction == "decode":
            shift = -shift  # Reverse the shift for decoding
        result = encrypt(text, shift)  # Call the encrypt function
        print(f"Result: {result}")

        restart = input(
            "Type 'yes' if you want to go again. Otherwise type 'no'.\n"
        ).lower()
        if restart != "yes":
            should_continue = False
            print("Goodbye!")


if __name__ == "__main__":
    main()
