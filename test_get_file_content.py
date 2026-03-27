from functions.get_file_content import get_file_content

print("Testing lorem.txt:")
result = get_file_content("calculator", "lorem.txt")
print(result[-250:])

print("\nTesting main.py:")
print(get_file_content("calculator", "main.py"))

print("\nTesting pkg/calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))

print("\nTesting /bin/cat:")
print(get_file_content("calculator", "/bin/cat"))

print("\nTesting missing file:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
