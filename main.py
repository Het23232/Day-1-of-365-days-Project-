"""
Personal Introduction Generator
A beginner-friendly Python command-line project.
"""

def ask(prompt, default=""):
    value = input(prompt).strip()
    return value if value else default


def generate_introduction(data):
    """Build a natural introduction from the user's details."""
    name = data["name"]
    age = data["age"]
    city = data["city"]
    education = data["education"]
    field = data["field"]
    skills = data["skills"]
    hobbies = data["hobbies"]
    goal = data["goal"]

    intro = f"Hello! My name is {name}."
    if age:
        intro += f" I am {age} years old."
    if city:
        intro += f" I am from {city}."
    if education:
        intro += f" I am currently studying {education}."
    if field:
        intro += f" My area of interest is {field}."
    if skills:
        intro += f" My skills include {skills}."
    if hobbies:
        intro += f" In my free time, I enjoy {hobbies}."
    if goal:
        intro += f" My current goal is to {goal}."
    intro += " I am always interested in learning new things and improving myself."
    return intro


def main():
    print("=" * 52)
    print("          PERSONAL INTRODUCTION GENERATOR")
    print("=" * 52)
    print("Enter your details below. Press Enter to skip any field.\n")

    data = {
        "name": ask("Your name: ", "Your Name"),
        "age": ask("Your age: "),
        "city": ask("Your city: "),
        "education": ask("Your education/course: "),
        "field": ask("Your field or area of interest: "),
        "skills": ask("Your skills (comma-separated): "),
        "hobbies": ask("Your hobbies (comma-separated): "),
        "goal": ask("Your current goal: "),
    }

    introduction = generate_introduction(data)

    print("\n" + "=" * 52)
    print("                 YOUR INTRODUCTION")
    print("=" * 52)
    print("\n" + introduction + "\n")

    save = ask("Do you want to save this introduction to a text file? (y/n): ").lower()
    if save in ("y", "yes"):
        filename = ask("Enter file name (without extension): ", "my_introduction")
        safe_name = "".join(ch for ch in filename if ch.isalnum() or ch in ("-", "_"))
        if not safe_name:
            safe_name = "my_introduction"
        path = f"{safe_name}.txt"
        with open(path, "w", encoding="utf-8") as file:
            file.write("MY PERSONAL INTRODUCTION\n\n")
            file.write(introduction)
        print(f"\nSaved successfully as: {path}")

    print("\nThank you for using Personal Introduction Generator!")


if __name__ == "__main__":
    main()
