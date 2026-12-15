course_credits = {"EE103": 4, "MATH145": 5, "PHYS121": 4, "ENG101": 3}
print(course_credits)

print(course_credits["MATH145"])
print(course_credits)

course_credits["CHEM121"] = 3
course_credits["ENG101"] = 4
print(course_credits)

del course_credits["PHYS121"]
print(course_credits)

code = input("Course code: ")
if code in course_credits:
    print(course_credits[code])
else:
    print("Course not found")
print(course_credits)

for course, credit in course_credits.items():
    print(f"{course}: {credit} credits")
print(course_credits)

print(f"Total credits: {sum(course_credits.values())}")
print(course_credits)
