
Course_dict = {"CSC101" : 3004, "CSC102" : 4501, "CSC103" : 6755, "NET101" : 1244, "COM241": 1411}
Instructor_dict = {"CSC101" : "Haynes", "CSC102" : "Alvarado", "CSC103" : "Rich", "NET101" : "Burke", "COM241" :"Lee"}
Meeting_dict = {"CSC101" : "8:00 am", "CSC102" : "9:00 am", "CSC103" : "10:00 am", "NET101": "11:00 am", "COM241" :"1:00 pm"} 

#menue
def menue():
    print("Please select a course from the following list:")
    for course in Course_dict.keys():
        print(course)
    course_selection = input("Enter the course code (e.g., CSC101): ").strip().upper()
    if course_selection in Course_dict:
        print(f"Course: {course_selection}")
        print(f"Room Number: {Course_dict[course_selection]}")
        print(f"Instructor: {Instructor_dict[course_selection]}")
        print(f"Meeting Time: {Meeting_dict[course_selection]}")
    else:
        print("Invalid course selection. Please try again.")

def main():
    while True:
        menue()
        cont = input("Do you want to select another course? (yes/no): ").strip().lower()
        if cont != 'yes':
            print("Exiting the program.")
            break
if __name__ == "__main__":
    main()