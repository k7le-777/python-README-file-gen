from InquirerPy import inquirer

project_title = inquirer.text(
    message="What is your project title?"
).execute()

print("You entered:", project_title)

