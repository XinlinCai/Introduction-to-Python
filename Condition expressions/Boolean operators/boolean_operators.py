from xml.sax.saxutils import prepare_input_source

name = "John"
age = 17

print(name == "John" or name == "Jane")  # Checks that name either equals to "John" to "Jane"

print(name == "John" and age >= 16)
