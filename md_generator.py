def generate_md(data):

    license_badges = {
        "MIT": "![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)",
        "GPLv3": "![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)",
        "Apache 2.0": "![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)",
        "BSD": "![License](https://img.shields.io/badge/License-BSD_3--Clause-blue.svg)",
        "None": ""
    }
    badge = license_badges.get(data['license'], "")
    markdown = f"{badge}\n\n" if badge else ""

    markdown += f"# {data['title']}\n\n"

    markdown += "## Table of Contents\n"
    markdown += "- [Description](#description)\n"
    if data['installation'].strip():
        markdown += "- [Installation](#installation)\n"
    if data['usage'].strip():
        markdown += "- [Usage](#usage)\n"
    markdown += "- [License](#license)\n"
    markdown += "- [Author](#author)\n"
    markdown += "- [Contact](#contact)\n\n"

    markdown += f"## Description\n{data['description']}\n\n"

    if data['installation'].strip():
        markdown += f"## Installation\n```\n{data['installation']}\n```\n\n"

    if data['usage'].strip():
        markdown += f"## Usage\n```\n{data['usage']}\n```\n\n"

    markdown += f"## License\n{data['license']}\n\n"

    markdown += f"## Author\n{data['author']}\n\n"

    contact = data['contact']
    if "github.com" in contact.lower() and "|" in contact:
        email, github = map(str.strip, contact.split("|"))
        markdown += f"## Contact\n- Email: {email}\n- GitHub: [{github}]({github})\n"
    else:
        markdown += f"## Contact\n{contact}\n"

    return markdown
