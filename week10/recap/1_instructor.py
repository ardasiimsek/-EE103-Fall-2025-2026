instructor = ('Anna Bell', '123456789')

full_name = input("Enter your full name: ")
student_id = input("Enter your student ID: ")
instructor = (full_name, student_id)

read_full_name = instructor[0]
list_full_name = read_full_name.split()
print(f"list_full_name = {list_full_name}")

full_name_sorted = sorted(list_full_name)
print(f"full_name_sorted = {full_name_sorted}")

list_full_name.reverse()
print(" ".join(list_full_name))
