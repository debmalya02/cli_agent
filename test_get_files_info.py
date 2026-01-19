from functions.get_files_info import get_files_info


def main():
    # Test 1: Current directory
    print("get_files_info(\"calculator\", \".\"):")
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    # Indent each line of the result
    for line in result.split("\n"):
        print(f"  {line}")
    print()
    
    # Test 2: pkg directory
    print("get_files_info(\"calculator\", \"pkg\"):")
    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    # Indent each line of the result
    for line in result.split("\n"):
        print(f"  {line}")
    print()
    
    # Test 3: /bin directory (should be outside working directory)
    print("get_files_info(\"calculator\", \"/bin\"):")
    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(f"    {result}")
    print()
    
    # Test 4: ../ directory (should be outside working directory)
    print("get_files_info(\"calculator\", \"../\"):")
    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(f"    {result}")


if __name__ == "__main__":
    main()
