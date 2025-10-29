def generate_md(data):
    markdown = ""

    license_badges = {
        "MIT": "![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)",
        "GPLv3": "![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)",
        "Apache 2.0": "![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)",
        "BSD": "![License](https://img.shields.io/badge/License-BSD_3--Clause-blue.svg)",
        "None": ""
    }
    badge = license_badges.get(data['license'], "")
    markdown += f"{badge}\n\n" if badge else ""

    markdown = ""
    if badge:
        markdown += f"{badge}\n\n"

    markdown += f"# {data['title']}\n\n"
    markdown += f"## Description\n{data['description']}\n\n"

    toc_sections = []
    toc_sections = []
    if data.get("installation"): toc_sections.append("- [Installation](#installation)")
    if data.get("usage"): toc_sections.append("- [Usage](#usage)")
    toc_sections += ["- [License](#license)", "- [Author](#author)", "- [Contact](#contact)"]
    
    markdown += "## Table of Contents\n" + "\n".join(toc_sections) + "\n\n"

    if data.get("installation"):
        markdown += f"## Installation\n```bash\n{data['installation']}\n```\n\n"

    if data.get("usage"):
        markdown += f"## Usage\n```bash\n{data['usage']}\n```\n\n"

    markdown += f"## License\n{data['license']}\n\n"

    markdown += f"## Author\n{data['author']}\n\n"

    contact = data["contact"]
    if "|" in contact:
        email, github = [part.strip() for part in contact.split("|", 1)]
        markdown += f"## Contact\n- **Email:** {email}\n- **GitHub:** [{github}]({github})\n"
    else:
        markdown += f"## Contact\n- **Email:** {contact}\n"

    return markdown
