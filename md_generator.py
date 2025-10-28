def generate_md(data):
    
    markdown = f"# {data['title']}\n\n"
    markdown += f"## Description\n{data['description']}\n\n"
    markdown += "## Installation\n"
    markdown += f"{data['installation']}\n\n"
    markdown += "## Usage\n"
    markdown += f"{data['usage']}\n\n"
    markdown += f"## License\nThis project is licensed under the {data['license']} license.\n\n"
    markdown += f"## Author\n{data['author']}\n\n"
    markdown += f"## Contact\n{data['contact']}\n"

    return markdown