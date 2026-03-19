class RomanConverter:
    def int_to_roman(self, num):
        val_map = (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),(100, "C"), (90, "XC"), (50, "L"), (40, "XL"),(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        roman_num = ""
        for i, r in val_map:
            count = num // i
            roman_num += r * count
            num %= i
        return roman_num
try:
    user_input = int(input("Enter an integer to convert to Roman: "))
    converter = RomanConverter()
    result = converter.int_to_roman(user_input)
    print(f"The Roman numeral equivalent of {user_input} is: {result}")
except ValueError:
    print("Invalid input! Please enter a whole number (integer).")
