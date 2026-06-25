from functions.get_files_info import get_files_info
def format_output(result_string: str, indent: str = "  ") -> str:
    return "\n".join(f"{indent}{line}" for line in result_string.splitlines())
def main():
    print ("get_files_info('calculator', '.'):")
    print("Result for current directory:")
    res1 = get_files_info("calculator", ".")
    print(format_output(res1))
    print()

    print ("get_files_info('calculator','pkg'):")
    print ("Result for 'pkg' directory:")
    res2 = get_files_info("calculator", "pkg")
    print(format_output(res2))
    print()

    print ("get_files_info('calculator', '/bin'):")
    print("Result for '/bin' directory:")
    res3 = get_files_info("calculator", "/bin")
    print(format_output(res3, indent="    "))
    print()

    print ("get_files_info('calculator', '../'):")
    print("Result for '../' directory:")
    res4= get_files_info("calculator", "../")
    print(format_output(res4, indent="    "))



if __name__ == "__main__":
    main()
