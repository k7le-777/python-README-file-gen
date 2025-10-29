# Python README File Generator

A command-line Python tool that interactively generates professional `README.md` files for your GitHub projects using GitHub-flavored Markdown.
---

## Features


- Interactive CLI prompts using **InquirerPy**
- Auto-generates a structured `README.md` file
- Includes license badge support (MIT, BSD, GPLv3, Apache)
- Error-handling for empty inputs
- Confirmation before writing files
- Simple modular design (separation between logic and markdown generation)

---

## Setup Instructions

### 1. Clone this repository
```bash
git clone <your-repo-url>
cd py-readme-generator
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate    
venv\Scripts\activate 
```

### 3. Install dependencies
```bash
python -m venv venv
source venv/bin/activate    
venv\Scripts\activate 
```

### 4. Run the application
```bash
python main.py
```

## Example Output

After answering the prompts, a `README.md` will be created with your details.

**Example:**

```bash
? What is your project title? my-cool-app
? Provide a short description: This app does cool things.
? Enter usage information: python app.py
? Choose a license: MIT
...
README.md has been generated successfully!


## Technologies Used
- Python 3.10+
- InquirerPy
- Markdown

