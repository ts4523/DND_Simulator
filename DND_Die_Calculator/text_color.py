from colorama import Fore


def main():
    print(Fore.RED + 'This text is red in color')
    print(Fore.RESET + 'This text is normal')
    print("\033[1;30m text color 1;30m: black")
    print("\033[1;31m text color 1;31m: red \033[0m")
    print("holdover text")
    print("\033[1;32m text color 1;32m: green")
    print("\033[1;33m text color 1;33m: yellow")
    print("\033[1;34m text color 1;34m: blue")
    print("\033[1;35m text color 1;35m: purple")
    print("\033[1;36m text color 1;36m: cyan")
    print("\033[1;37m text color 1;37m: grey")
    print("\033[1;38m text color 1;38m and all else: white")
    print("\033[2;30m text color 2;30m: black thin")
    print("\033[2;31m text color 2;31m: red thin")
    print("\033[3;32m text color 2;32m: green thin")
    print("\033[3;31m text color 3;31m: red thin itallic \033")
    print("holdover text")
    print("\033[1;38m change to white")
    print("\033[1;34m change to blue")
    print("\033[1;30;40m Dark Gray \033[0m")
    print("holdover text")


if __name__ == '__main__':
    main()
