from arrays import LETTERS_NAME, LETTERS_LAST_NAME
from functions.create_full_name import create_full_name 
from functions.get_letter import get_letter

my_full_name = create_full_name(LETTERS_NAME, LETTERS_LAST_NAME)

print(my_full_name)
print(list(my_full_name))
print(get_letter(my_full_name, 7))