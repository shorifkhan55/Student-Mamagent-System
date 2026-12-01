from search_student import find_student
from data_store import students_dic, get_student_identity, find_student

# FUNCTION: Delete student
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    student = find_student(student_id)

    if student is None:
        print("Student not found.")
        return

    students_dic.remove(student)
    print("Student deleted successfully!")