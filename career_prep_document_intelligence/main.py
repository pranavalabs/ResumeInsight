import os

# Extract important keywords from text
def extract_keywords(text):
    stop_words = {
        "the", "and", "a", "an", "with",
        "for", "to", "of", "in", "on",
        "is", "are", "looking"
    }

    words = text.lower().split()

    filtered_words = set()

    for word in words:
        if word not in stop_words:
            filtered_words.add(word)

    return filtered_words


# Compare resume and job description
def compare_documents(resume, jd):
    resume_words = extract_keywords(resume)
    jd_words = extract_keywords(jd)

    matched = resume_words.intersection(jd_words)
    missing = jd_words - resume_words

    if len(jd_words) == 0:
        score = 0
    else:
        score = (len(matched) / len(jd_words)) * 100

    return matched, missing, score


# Generate and save report
def generate_report(result):
    matched, missing, score = result

    matched_text = ", ".join(sorted(matched))
    missing_text = ", ".join(sorted(missing))

    report = f"""
===== ANALYSIS REPORT =====
Matched Skills: {matched_text}
Missing Skills: {missing_text}
Match Score: {round(score, 2)} %
"""

    print(report)

    base_dir = os.path.dirname(__file__)
    report_path = os.path.join(base_dir, "reports", "report.txt")

    with open(report_path, "a") as f:
        f.write(report)
        f.write("\n" + "=" * 50 + "\n")


# Read resume file
def read_resume_file():
    try:
        base_dir = os.path.dirname(__file__)
        resume_path = os.path.join(base_dir, "data", "resume.txt")


        with open(resume_path, "r") as f:
            return f.read()

    except FileNotFoundError:
        print("Resume file not found.")
        return None


# Read job description file
def read_jd_file():
    try:
        base_dir = os.path.dirname(__file__)
        jd_path = os.path.join(base_dir, "data", "job_description.txt")

        with open(jd_path, "r") as f:
            return f.read()

    except FileNotFoundError:
        print("Job description file not found.")
        return None


# Main menu
def main():
    while True:
        print("\n===== CAREER PREP TOOL =====")
        print("1. Analyze from files")
        print("2. Analyze manual input")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            resume = read_resume_file()
            jd = read_jd_file()

            if resume is None or jd is None:
                print("Error reading one or both files.")
                continue

            result = compare_documents(resume, jd)
            generate_report(result)

        elif choice == "2":
            resume = input("Enter your resume text: ")
            jd = input("Enter job description text: ")

            if not resume.strip() or not jd.strip():
                print("Resume and Job Description cannot be empty.")
                continue

            result = compare_documents(resume, jd)
            generate_report(result)

        elif choice == "3":
            print("Exiting tool...")
            break

        else:
            print("Invalid choice. Try again.")


main()