"""Show the ASCII code of every character in two names."""


def ascii_codes(name):
    """Return the character code of every character in a name."""
    return [ord(character) for character in name]


def main():
    first = input("Enter your first name: ")
    second = input("Enter your second name: ")

    print(f"{first}: {ascii_codes(first)}")
    print(f"{second}: {ascii_codes(second)}")


if __name__ == "__main__":
    main()
