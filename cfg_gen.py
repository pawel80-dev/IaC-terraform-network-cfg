import secrets
import string


SOLUTION_PATH = "/data/ff/config1.yaml"

def read_folder_structure(path: str):
    pass


def read_file(path: str) -> None:
    pass


def password_key_generator(pass_length: int = 18, min_lower_case: int = 1, min_upper_case: int = 1, 
                           min_digit: int = 3, min_spec: int = 3) -> str:
    # string.punctuation
    cisco_special = "!@#$%^&*()-_=+[]{}:;,.<>"  # no " and ?
    possible_characters = string.ascii_letters + string.digits + cisco_special
    while True:
        # first, generate a password, and then check if the conditions are met
        password = ''.join(secrets.choice(possible_characters) for i in range(pass_length))
        if (
            sum(c.islower() for c in password) >= min_lower_case and 
            sum(c.isupper() for c in password) >= min_upper_case and 
            sum(c.isdigit() for c in password) >= min_digit and
            # 1 is the value yielded for each matching character
            sum(1 for c in password if c in cisco_special) >= min_spec
            ):
            break

    return password


def main() -> None:
    password = password_key_generator()
    print(password)


if __name__ == "__main__":
    main()