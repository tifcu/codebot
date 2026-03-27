from functions.get_files_info import get_files_info

print("Result for current directory:")
print(get_files_info("calculator", "."))
print("\nResult for pkg directory:")
print(get_files_info("calculator", "pkg"))
print("\nTrying to escape:")
print(get_files_info("calculator", "../"))
