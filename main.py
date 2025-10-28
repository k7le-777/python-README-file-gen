from InquirerPy import inquirer
from md_generator import generate_md
from InquirerPy.validator import EmptyInputValidator


def main():
    print("You are creating a README with Python!\n:")
    project_info = get_project_info()
    markdown_content = generate_md(project_info)

    confirm = inquirer.confirm(
        message="Do you want to generate README.md file now?",
        default=True
    ).execute()

    if confirm:
        with open("README.md", "w") as readme_file:
            readme_file.write(markdown_content)
        print("\nREADME.md has been generated successfully!")
    else:
        print("\nREADME.md creation canceled.")


def get_project_info():
    project_title = inquirer.text(
        message="What is your project title?",
        validate=EmptyInputValidator(),
        invalid_message="Project title cannot be empty!"
    ).execute()

    description = inquirer.text(
        message="Provide a short description:",
        validate=EmptyInputValidator(),
        invalid_message="Description is emmpty yo!"
    ).execute()

    installation = inquirer.text(
        message="Enter installation instructions:",
        validate=EmptyInputValidator(),
        invalid_message="Installation instructions is empty yo!"
    ).execute()

    usage = inquirer.text(
        message="Enter usage information:",
        validate=EmptyInputValidator(),
        invalid_message="Usage information is empty yo!"
    ).execute()

    license_type = inquirer.select(
        message="Choose a license:",
        choices=["BSD", "MIT", "GPLv3", "Apache 2.0", "None"],
    ).execute()

    author = inquirer.text(
        message="Enter author name:",
        validate=EmptyInputValidator(),
        invalid_message="Author name is empty yo!"
    ).execute()

    contact = inquirer.text(
        message="Contact (email & GitHub):",
        validate=EmptyInputValidator(),
        invalid_message="Contact information is empty yo!"
    ).execute()

    return {
        "title": project_title,
        "description": description,
        "installation": installation,
        "usage": usage,
        "license": license_type,
        "author": author,
        "contact": contact,
    }


    
    

    

    



if __name__ == "__main__":
    main()


