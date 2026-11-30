"""
Student Course Registration System
----------------------------------
A beginner-friendly CLI project that demonstrates two data structures:

1. A Circular Linked List stores the available courses. After the last
   course, the list points back to the first course.
2. A Queue stores the waitlist for each course. Students are added and
   removed in FIFO (First In, First Out) order.

Run this file with:  python main.py
"""


class CourseNode:
    """One node in the circular linked list. Each node holds a Course."""

    def __init__(self, course):
        self.course = course
        self.next = None


class CircularLinkedList:
    """
    A singly linked list whose last node points back to the first node.

    The chain looks like this:
        Python -> Data Structures -> Web Development
          ^                                      |
          +--------------------------------------+

    Because there is no None at the end, we must stop a traversal when we
    return to the head node.
    """

    def __init__(self):
        self.head = None

    def add_course(self, course):
        """Add a course to the end of the circular list."""
        new_node = CourseNode(course)

        if self.head is None:
            # A single node must point to itself to stay circular.
            self.head = new_node
            self.head.next = self.head
            return

        # Walk until the node that links back to the head is found.
        current = self.head
        while current.next is not self.head:
            current = current.next

        current.next = new_node
        new_node.next = self.head

    def all_courses(self):
        """Return every course in list order."""
        courses = []
        if self.head is None:
            return courses

        current = self.head
        while True:
            courses.append(current.course)
            current = current.next

            if current is self.head:
                break

        return courses

    def find_course(self, course_name):
        """Find a course by name (case-insensitive). Return None if missing."""
        if self.head is None:
            return None

        search_name = course_name.strip().lower()
        current = self.head

        while True:
            if current.course.name.lower() == search_name:
                return current.course

            current = current.next
            if current is self.head:
                break

        return None

    def display_courses(self):
        """Show the circular chain and the details of every course."""
        courses = self.all_courses()
        if not courses:
            print("\nNo courses are available.")
            return

        print("\n--- Available Courses ---")
        print("Circular order:")
        course_names = " -> ".join(course.name for course in courses)
        print(f"{course_names} -> back to {courses[0].name}")

        print("\nCourse details:")
        for number, course in enumerate(courses, start=1):
            if course.is_full():
                seat_status = "FULL"
            else:
                seat_status = f"{course.available_seats()} seat(s) open"

            print(
                f"{number}. {course.name:<18} | "
                f"Enrolled: {len(course.students)}/{course.capacity} | "
                f"Waitlist: {course.waitlist.size()} | {seat_status}"
            )


class WaitlistNode:
    """One node in the waitlist queue."""

    def __init__(self, student_name):
        self.student_name = student_name
        self.next = None


class Queue:
    """
    A FIFO queue built from linked nodes (no collections.deque).

    front -> student A -> student B -> student C <- rear

    Students leave from the front and join at the rear.
    """

    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def enqueue(self, student_name):
        """Add a student to the back of the queue."""
        new_node = WaitlistNode(student_name)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self._size += 1

    def dequeue(self):
        """Remove and return the student at the front of the queue."""
        if self.is_empty():
            return None

        removed_node = self.front
        self.front = removed_node.next

        if self.front is None:
            self.rear = None

        self._size -= 1
        return removed_node.student_name

    def peek(self):
        """Return the first student without removing them."""
        if self.is_empty():
            return None
        return self.front.student_name

    def is_empty(self):
        return self.front is None

    def size(self):
        return self._size

    def contains(self, student_name):
        """Check whether a student is already in the queue."""
        target = student_name.strip().lower()
        current = self.front

        while current is not None:
            if current.student_name.lower() == target:
                return True
            current = current.next

        return False

    def names(self):
        """Return the queue contents in FIFO order."""
        students = []
        current = self.front

        while current is not None:
            students.append(current.student_name)
            current = current.next

        return students


class Course:
    """Details for one course, including enrolled students and its waitlist."""

    def __init__(self, name, capacity=2):
        self.name = name
        self.capacity = capacity
        self.students = []
        self.waitlist = Queue()

    def is_full(self):
        return len(self.students) >= self.capacity

    def available_seats(self):
        return max(0, self.capacity - len(self.students))

    def has_student(self, student_name):
        target = student_name.strip().lower()
        return any(student.lower() == target for student in self.students)

    def add_student(self, student_name):
        self.students.append(student_name)

    def remove_student(self, student_name):
        target = student_name.strip().lower()

        for index, student in enumerate(self.students):
            if student.lower() == target:
                self.students.pop(index)
                return True

        return False

    def waitlist_position(self, student_name):
        """Return a 1-based position, or None if the student is not waiting."""
        target = student_name.strip().lower()

        for position, student in enumerate(self.waitlist.names(), start=1):
            if student.lower() == target:
                return position

        return None


def create_course_list():
    """Create the course catalogue stored in a circular linked list."""
    course_list = CircularLinkedList()
    course_list.add_course(Course("Python Basics", capacity=2))
    course_list.add_course(Course("Data Structures", capacity=2))
    course_list.add_course(Course("Web Development", capacity=2))
    return course_list


def register_for_course(course_list):
    """Register a student, or place them on the queue if the course is full."""
    print("\n--- Register for a Course ---")
    student_name = input("Enter student name: ").strip()

    if not student_name:
        print("Student name cannot be empty.")
        return

    course_name = input("Enter course name: ").strip()
    course = course_list.find_course(course_name)

    if course is None:
        print(f"Course '{course_name}' was not found.")
        return

    if course.has_student(student_name):
        print(f"{student_name} is already registered for {course.name}.")
        return

    # If the course is full, the student joins the FIFO waitlist.
    if course.is_full():
        if course.waitlist.contains(student_name):
            position = course.waitlist_position(student_name)
            print(
                f"{course.name} is full. {student_name} is already on the "
                f"waitlist at position {position}."
            )
        else:
            course.waitlist.enqueue(student_name)
            position = course.waitlist.size()
            print(f"{course.name} is full. {student_name} joined the waitlist.")
            print(f"Waitlist position: {position}")

        return

    course.add_student(student_name)
    print(f"Success! {student_name} registered for {course.name}.")
    print(f"Seats remaining: {course.available_seats()}")


def check_waitlist(course_list):
    """Display the FIFO waitlist for a course."""
    print("\n--- Check Waitlist Status ---")
    course_name = input("Enter course name: ").strip()
    course = course_list.find_course(course_name)

    if course is None:
        print(f"Course '{course_name}' was not found.")
        return

    print(f"\nCourse: {course.name}")
    print(f"Enrolled: {len(course.students)}/{course.capacity}")

    waiting_students = course.waitlist.names()
    if not waiting_students:
        print("Waitlist is empty.")
        if course.is_full():
            print("The course is full. The next registration will start the waitlist.")
        else:
            print(f"{course.available_seats()} seat(s) are currently available.")
        return

    print("Waitlist (first person is next in line):")
    for position, student_name in enumerate(waiting_students, start=1):
        print(f"  {position}. {student_name}")


def drop_course(course_list):
    """
    Remove an enrolled student. If someone is waiting, promote the first
    student in the queue into the newly opened seat.
    """
    print("\n--- Drop a Course ---")
    student_name = input("Enter student name: ").strip()

    if not student_name:
        print("Student name cannot be empty.")
        return

    course_name = input("Enter course name: ").strip()
    course = course_list.find_course(course_name)

    if course is None:
        print(f"Course '{course_name}' was not found.")
        return

    if not course.remove_student(student_name):
        if course.waitlist.contains(student_name):
            print(f"{student_name} is on the waitlist, not enrolled in {course.name}.")
        else:
            print(f"{student_name} is not registered for {course.name}.")
        return

    print(f"{student_name} dropped {course.name}.")

    # A seat is now free, so move the first person in the queue into the course.
    if not course.waitlist.is_empty():
        promoted_student = course.waitlist.dequeue()
        course.add_student(promoted_student)
        print(
            f"Seat opened! {promoted_student} was promoted from the waitlist "
            f"and is now enrolled in {course.name}."
        )
    else:
        print(f"A seat is now open in {course.name}.")


def show_menu():
    print("\n" + "=" * 52)
    print("        STUDENT COURSE REGISTRATION SYSTEM")
    print("=" * 52)
    print("1. View Available Courses")
    print("2. Register for a Course")
    print("3. Check Waitlist Status")
    print("4. Drop a Course (opens a waitlist seat)")
    print("5. Exit")


def main():
    course_list = create_course_list()

    print("Welcome to the Student Course Registration System!")
    print("Each course has 2 seats. Full courses use a FIFO waitlist.")

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            course_list.display_courses()
        elif choice == "2":
            register_for_course(course_list)
        elif choice == "3":
            check_waitlist(course_list)
        elif choice == "4":
            drop_course(course_list)
        elif choice == "5":
            print("\nThank you for using the Student Course Registration System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram closed.")
