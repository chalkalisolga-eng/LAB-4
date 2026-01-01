def generate_characters():
    start_char = input()
    end_char = input()

    start_code = ord(start_char)
    end_code = ord(end_char)

    result = ""

    for code in range(start_code, end_code + 1):
        result += chr(code)

    print(result)

generate_characters()

generate_characters()