class Student:
    def __init__(self, name) -> None:
        self.name = name
        print(f'Hello, {self.name}. Welcome!')

    def view_assignment(self, assignment_name) -> None:
        print(f'{self.name} is viewing {assignment_name}')

class Teacher(Student):
    def create_assignment(self, assignment_name) -> None:
        print(f'{self.name} created {assignment_name}')

class Administrator(Teacher):
    def add_user(self, user_name) -> None:
        print(f'{self.name} is adding {user_name}')

    def delete_user(self, user_name) -> None:
        print(f'{self.name} is deleting {user_name}')

def login_menu() -> str:
    print('1. Student')
    print('2. Teacher')
    print('3. Administrator')
    print('4. Exit')

    login_input: str = input('Enter one of the following numbers from above: ')

    return login_input

if __name__ == '__main__':

    while True:
        choice = login_menu()

        if choice == '1':
            student_name: str = input('Enter your name, student: ')
            student: Student = Student(student_name)

        elif choice == '2':
            teacher_name: str = input('Enter your name, teacher: ')
            teacher: Teacher = Teacher(teacher_name)

        elif choice == '3':
            admin_name: str = input('Enter your name, administrator: ')
            admin: Administrator = Administrator(admin_name)

        elif choice == '4':
            print('Exiting program...')
            break

        else:
            print('Invalid input. Try again')