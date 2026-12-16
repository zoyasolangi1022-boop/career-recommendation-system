# ==========================================
# AI-BASED CAREER RECOMMENDATION SYSTEM
# ==========================================

print("=" * 50)
print("AI-BASED CAREER RECOMMENDATION SYSTEM")
print("=" * 50)

print("\nWelcome to Career Recommendation System!")
print("Find careers according to your skills and interests.")
# ==========================================
# PHASE 2 - PERSONAL INFORMATION
# ==========================================

print("\n========== PERSONAL INFORMATION ==========")

name = input("Enter your name: ")
age = input("Enter your age: ")
qualification = input("Enter your qualification: ")

print("\nYour Information:")
print("Name:", name)
print("Age:", age)
print("Qualification:", qualification)
# ==========================================
# PHASE 3 - ACADEMIC INTERESTS
# ==========================================

print("\n========== ACADEMIC INTERESTS ==========")

print("\nAvailable Subjects:")
print("1. Computer Science")
print("2. Mathematics")
print("3. Biology")
print("4. Business")
print("5. Arts")
print("6. English")

favorite_subject = input("\nEnter your favorite subject: ")
strongest_subject = input("Enter your strongest subject: ")

print("\nYour Academic Interests:")
print("Favorite Subject:", favorite_subject)
print("Strongest Subject:", strongest_subject)
# ==========================================
# PHASE 4 - SKILLS ASSESSMENT
# ==========================================

print("\n========== SKILLS ASSESSMENT ==========")

print("\nRate your skills from 1 to 5:")
print("1 = Beginner")
print("5 = Excellent")

problem_solving = int(input("Problem Solving (1-5): "))
communication = int(input("Communication (1-5): "))
creativity = int(input("Creativity (1-5): "))
mathematics = int(input("Mathematics (1-5): "))
programming = int(input("Programming (1-5): "))
designing = int(input("Designing (1-5): "))

print("\nSkills Assessment Completed!")
# ==========================================
# PHASE 5 - CAREER INTERESTS
# ==========================================

print("\n========== CAREER INTERESTS ==========")

print("\nChoose your career interest:")
print("1. Technology")
print("2. Healthcare")
print("3. Business")
print("4. Arts and Design")
print("5. Teaching")

career_interest = input("Enter your career interest: ")

print("\nCareer Interest Selected:", career_interest)
# ==========================================
# PHASE 6 - WORK PREFERENCES
# ==========================================

print("\n========== WORK PREFERENCES ==========")

print("\nChoose your preferred work style:")
print("1. Office Work")
print("2. Remote Work")
print("3. Team-Based Work")
print("4. Creative Work")
print("5. Field Work")

work_preference = input("Enter your work preference: ")

print("\nWork Preference Selected:", work_preference)
# ==========================================
# PHASE 7 - CAREER DATABASE
# ==========================================

careers = {
    "Software Engineer": ["Programming", "Problem Solving"],
    "Data Scientist": ["Mathematics", "Programming"],
    "Graphic Designer": ["Creativity", "Designing"],
    "Doctor": ["Biology", "Healthcare"],
    "Digital Marketer": ["Communication", "Creativity"],
    "Cybersecurity Analyst": ["Technology", "Problem Solving"],
    "Teacher": ["Communication", "Teaching"],
    "Accountant": ["Mathematics", "Business"],
    "Web Developer": ["Programming", "Creativity"],
    "AI Engineer": ["Mathematics", "Programming"]
}

print("\n========== AVAILABLE CAREERS ==========")

for career in careers:
    print("-", career)
   # ==========================================
# PHASE 8 - CAREER RECOMMENDATION LOGIC
# ==========================================

career_scores = {}

for career in careers:
    career_scores[career] = 0

# Rule 1 - Software Engineer
if programming >= 3 and problem_solving >= 3:
    career_scores["Software Engineer"] += 5

# Rule 2 - Data Scientist
if mathematics >= 3 and programming >= 3:
    career_scores["Data Scientist"] += 5

# Rule 3 - AI Engineer
if mathematics >= 4 and programming >= 4:
    career_scores["AI Engineer"] += 5

# Rule 4 - Graphic Designer
if creativity >= 3 and designing >= 3:
    career_scores["Graphic Designer"] += 5

# Rule 5 - Digital Marketer
if communication >= 3 and creativity >= 3:
    career_scores["Digital Marketer"] += 5

# Rule 6 - Cybersecurity Analyst
if problem_solving >= 4 and career_interest == "1":
    career_scores["Cybersecurity Analyst"] += 5

# Rule 7 - Doctor
if favorite_subject.lower() == "biology" or strongest_subject.lower() == "biology":
    career_scores["Doctor"] += 5

# Rule 8 - Teacher
if communication >= 4 and career_interest == "5":
    career_scores["Teacher"] += 5

# Rule 9 - Accountant
if mathematics >= 3 and career_interest == "3":
    career_scores["Accountant"] += 5

# Rule 10 - Web Developer
if programming >= 3 and creativity >= 3:
    career_scores["Web Developer"] += 5

print("\n========== CAREER SCORES ==========")

for career, score in career_scores.items():
    print(career, ":", score)
    # ==========================================
# PHASE 9 - RANK CAREER RECOMMENDATIONS
# ==========================================

sorted_careers = sorted(
    career_scores.items(),
    key=lambda item: item[1],
    reverse=True
)

print("\n========== TOP CAREER RECOMMENDATIONS ==========")

for career, score in sorted_careers:
    if score > 0:
        match_percentage = (score / 5) * 100
        print(career, "-", match_percentage, "% Match")
         # ==========================================
# PHASE 10 - CAREER DETAILS
# ==========================================

career_details = {
    "Software Engineer": {
        "description": "Develops software and computer applications.",
        "skills": "Programming and Problem Solving",
        "scope": "Software companies and IT industry"
    },

    "Data Scientist": {
        "description": "Analyzes data to find useful information.",
        "skills": "Mathematics and Programming",
        "scope": "Data analytics and technology companies"
    },

    "Graphic Designer": {
        "description": "Creates visual designs and graphics.",
        "skills": "Creativity and Designing",
        "scope": "Media, advertising and design agencies"
    },

    "Doctor": {
        "description": "Diagnoses and treats patients.",
        "skills": "Biology and Medical Knowledge",
        "scope": "Hospitals and healthcare centers"
    },

    "Digital Marketer": {
        "description": "Promotes products and services online.",
        "skills": "Communication and Creativity",
        "scope": "Digital marketing agencies and businesses"
    },

    "Cybersecurity Analyst": {
        "description": "Helps protect computer systems and data.",
        "skills": "Technology and Problem Solving",
        "scope": "IT security and cybersecurity companies"
    },

    "Teacher": {
        "description": "Educates and guides students.",
        "skills": "Communication and Teaching",
        "scope": "Schools and educational institutions"
    },

    "Accountant": {
        "description": "Manages financial records and accounts.",
        "skills": "Mathematics and Business",
        "scope": "Companies and financial organizations"
    },

    "Web Developer": {
        "description": "Creates and maintains websites.",
        "skills": "Programming and Creativity",
        "scope": "Web development and IT companies"
    },

    "AI Engineer": {
        "description": "Develops systems using artificial intelligence.",
        "skills": "Mathematics and Programming",
        "scope": "AI and technology industry"
    }
}

print("\n========== CAREER INFORMATION ==========")

for career, score in sorted_careers:
    if score > 0:
        print("\nCareer:", career)
        print("Description:", career_details[career]["description"])
        print("Required Skills:", career_details[career]["skills"])
        print("Future Scope:", career_details[career]["scope"])
        print("-" * 40)
        # ==========================================
# PHASE 11 - FINAL CAREER MATCHING
# ==========================================

print("\n========== FINAL CAREER MATCHING ==========")

eligible_careers = []

for career, score in sorted_careers:
    if score > 0:
        eligible_careers.append(career)

if len(eligible_careers) > 0:

    print("\nYour Best Career Matches:")

    for number, career in enumerate(eligible_careers, start=1):
        print(number, "-", career)

else:
    print("\nNo strong career match found.")
    print("Try improving your skills and exploring more interests.")
    # ==========================================
# PHASE 12 - FINAL STUDENT REPORT
# ==========================================

print("\n")
print("=" * 50)
print("       FINAL CAREER RECOMMENDATION REPORT")
print("=" * 50)

print("\nSTUDENT INFORMATION")
print("Name:", name)
print("Age:", age)
print("Qualification:", qualification)

print("\nACADEMIC INTERESTS")
print("Favorite Subject:", favorite_subject)
print("Strongest Subject:", strongest_subject)

print("\nSKILLS")
print("Problem Solving:", problem_solving, "/5")
print("Communication:", communication, "/5")
print("Creativity:", creativity, "/5")
print("Mathematics:", mathematics, "/5")
print("Programming:", programming, "/5")
print("Designing:", designing, "/5")

print("\nPREFERENCES")
print("Career Interest:", career_interest)
print("Work Preference:", work_preference)

print("\nRECOMMENDED CAREERS")

if eligible_careers:
    for number, career in enumerate(eligible_careers, start=1):
        print(number, ".", career)
else:
    print("No matching career found.")

print("\n" + "=" * 50)
print("Thank you for using our Career Recommendation System!")
print("=" * 50)