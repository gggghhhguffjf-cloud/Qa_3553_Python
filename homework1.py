def print_string_reverse(textt: str):
    if not textt or textt.strip() == "":
        return "Wrong String"
    return textt[::-1]
print(print_string_reverse("Shalom"))

def is_isr_phone_number(phone: str) -> bool:
    prefixes = ("050", "051", "052", "053", "054", "055", "058")
    if phone.startswith(prefixes) and len(phone) == 10 and phone.isdigit():
        return True
    return False
print(is_isr_phone_number(""))

def get_words_reverse(s:str):
    for a in reversed(s):
        print(a, end=" ")
get_words_reverse("Shalom world ")
print()

def get_words_reverse(s: str):
    words = s.split()
    return " ".join(words and " "[::-1])

print((get_words_reverse("Hello world")))

