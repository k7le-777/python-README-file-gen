from InquirerPy import inquirer


def get_project_info():
    project_title = inquirer.text(
        message="What is your project title?"
    ).execute()

    description = inquirer.text(
        message="Provide a short description:"
    ).execute()

    installation = inquirer.text(
        message="Enter installation instructions:"
    ).execute()

    usage = inquirer.text(
        message="Enter usage information:"
    ).execute()

    license = inquirer.select(
        message="Choose a license:",
        choices=["BSD", "MIT", "GPLv3", "Apache 2.0", "None"],
    ).execute()

    author = inquirer.text(
        message="Enter author name:"
    ).execute()

    contact = inquirer.text(
        message="Contact (email & GitHub):"
    ).execute()

    return {
        "title": project_title,
        "description": description,
        "installation": installation,
        "usage": usage,
        "license": license,
        "author": author,
        "contact": contact,
    }

def main():
    print("You are creating a README with Python!\n:")
    project_info = get_project_info()
    print("\n Collected project info:")
    for key, value in project_info.items():
        print(f"{key.capitalize()}: {value}")


if __name__ == "__main__":
    main()


