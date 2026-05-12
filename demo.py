class course:
    def __init__():
        print("This is constructor call")
    
    def getData(name, fee, duration):
        course_name = name
        course_fee = fee
        course_duration = duration

        print(f"Course name: {course_name}\nCoruse Fee: {course_fee}\nCourse duration: {course_duration} months")


course.getData("Python", 5000, 3)

name_input = input("Enter course name: ")
fee_inupt = int(input("Enter course fee:"))
duration_input = int(input("Enter course duration in months: "))

course.getData(name_input, fee_inupt, duration_input)

