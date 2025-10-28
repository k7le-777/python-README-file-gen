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

    markdown += f"# {data['title']}\n\n"

    toc = ["- [Description](#description)"]
    if data.get("installation", "").strip():
        toc.append("- [Installation](#installation)")
    if data.get("usage", "").strip():
        toc.append("- [Usage](#usage)")
    toc.extend(["- [License](#license)", "- [Author](#author)", "- [Contact](#contact)"])
    markdown += "## Table of Contents\n" + "\n".join(toc) + "\n\n"

    # Sections
    markdown += f"## Description\n{data['description']}\n\n"
    if data.get("installation", "").strip():
        markdown += f"## Installation\n```\n{data['installation']}\n```\n\n"
    if data.get("usage", "").strip():
        markdown += f"## Usage\n```\n{data['usage']}\n```\n\n"
    markdown += f"## License\n{data['license']}\n\n"
    markdown += f"## Author\n{data['author']}\n\n"

    contact = data.get("contact", "").strip()
    if "github.com" in contact.lower() and "|" in contact:
        email, github = map(str.strip, contact.split("|"))
        markdown += f"## Contact\n- Email: {email}\n- GitHub: [{github}]({github})\n"
    else:
        markdown += f"## Contact\n{contact}\n"

    return markdown
