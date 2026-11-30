# Student Course Registration System

**Student:** Lakshay Vijay  
**Roll No:** 25EACCC024  
**Language:** Python 3  
**Interface:** Command Line Interface (CLI)  
**Main file:** `main.py`

---

## Table of Contents

1. [What This Program Does](#1-what-this-program-does)
2. [Features](#2-features)
3. [How to Run](#3-how-to-run)
4. [Program Flow](#4-program-flow)
5. [Data Structures Used](#5-data-structures-used)
6. [Code Map by LOC](#6-code-map-by-loc)
7. [Function Reference](#7-function-reference)
8. [Example Walkthrough](#8-example-walkthrough)
9. [Testing Checklist](#9-testing-checklist)
10. [Presentation Notes](#10-presentation-notes)
11. [Limitations and Future Improvements](#11-limitations-and-future-improvements)

---

## 1. What This Program Does

The **Student Course Registration System** is a Python command-line application that lets a student:

- View the available courses.
- Register for a course by entering their name and the course name.
- Join a waitlist when a course is full.
- Check the waitlist for any course.
- Drop a course, which automatically gives the open seat to the first student in the waitlist.

The program starts with three courses, and each course has **2 seats**:

| Course | Capacity |
|---|---:|
| Python Basics | 2 |
| Data Structures | 2 |
| Web Development | 2 |

The course catalogue is stored in a **Circular Linked List**, and each course has its own **FIFO Queue** for the waitlist. Both data structures are written from scratch in `main.py`; no `collections.deque` or external library is used.

---

## 2. Features

- **Circular course display:** Shows the courses in circular order, for example:
  `Python Basics -> Data Structures -> Web Development -> back to Python Basics`.
- **Case-insensitive course lookup:** `python basics` and `Python Basics` both work.
- **Seat tracking:** Displays enrolled students, capacity, available seats, and waitlist size.
- **Duplicate protection:** A student cannot register twice for the same course or join the same waitlist twice.
- **FIFO waitlist:** The first student to join a full course's waitlist is the first student promoted when a seat opens.
- **Automatic promotion:** Dropping a course immediately moves the first waitlisted student into the course.
- **Input handling:** Empty names, invalid course names, invalid menu choices, and interruption with `Ctrl+C` are handled gracefully.
- **No external dependencies:** The project only requires Python 3.

---

## 3. How to Run

### Prerequisites

Check that Python 3 is installed:

```bash
python --version
```

On macOS or Linux, use `python3` if the `python` command is not available.

### Steps

1. Open a terminal.
2. Navigate to the project folder:

   ```bash
   cd "student-course-registration"
   ```

3. Start the program:

   ```bash
   python main.py
   ```

   On macOS or Linux:

   ```bash
   python3 main.py
   ```

4. Use the numbered menu to interact with the program:

   ```text
   1. View Available Courses
   2. Register for a Course
   3. Check Waitlist Status
   4. Drop a Course (opens a waitlist seat)
   5. Exit
   ```

The program does not save data to a file. Every time it is restarted, the courses are empty again.

---

## 4. Program Flow

### 4.1 Startup

`main()` calls `create_course_list()`, which creates the circular linked list and adds three `Course` objects to it. Each `Course` creates its own empty `Queue` for its waitlist.

```text
main()
  |
  +-- create_course_list()
  |     |
  |     +-- CircularLinkedList()
  |     +-- Course("Python Basics", 2)
  |     +-- Course("Data Structures", 2)
  |     +-- Course("Web Development", 2)
  |
  +-- show_menu() -> read choice -> call the selected feature
```

### 4.2 View Available Courses

The program calls `course_list.display_courses()`.

1. `all_courses()` traverses the circular linked list until it reaches the head again.
2. It prints the circular chain.
3. It prints each course's enrolled count, waitlist size, and seat status.

### 4.3 Register for a Course

The registration flow is:

```text
Enter student name and course name
        |
        v
Find the course in the circular linked list
        |
        +-- Course not found? -> Show an error and stop
        |
        v
Is the student already enrolled?
        |
        +-- Yes -> Show a duplicate-registration message and stop
        |
        v
Is the course full?
        |
        +-- No -> Add the student to the course
        |
        +-- Yes
              |
              v
        Is the student already on the waitlist?
              |
              +-- Yes -> Show their current position
              |
              +-- No  -> enqueue() the student
                         and show their new position
```

A course is full when `len(course.students) >= course.capacity`.

### 4.4 Check Waitlist Status

The program finds the requested course and prints:

- The course name.
- The number of enrolled students versus capacity.
- Every student in the waitlist in FIFO order.
- A note about whether the course is full or has seats available.

### 4.5 Drop a Course and Promote a Waitlisted Student

Dropping a course is what opens a new seat:

```text
Find the course
      |
      v
Remove the enrolled student
      |
      v
Is the waitlist empty?
      |
      +-- Yes -> A seat is now open
      |
      +-- No  -> dequeue() the first student
                and enroll that student in the course
```

The promoted student is always the student at the **front** of the queue. This is why the waitlist behaves like a real first-come, first-served line.

### 4.6 Exit

Choosing option `5` exits the menu loop and ends the program cleanly. `Ctrl+C` is also handled with a friendly closing message.

---

## 5. Data Structures Used

### 5.1 Circular Linked List

The course catalogue is stored in a custom `CircularLinkedList`. Each `CourseNode` stores:

- `course`: a `Course` object.
- `next`: a reference to the next node.

The last node points back to the head instead of pointing to `None`:

```text
+----------------+     +------------------+     +-------------------+
| Python Basics  | --> | Data Structures  | --> | Web Development   |
+----------------+     +------------------+     +-------------------+
        ^                                                   |
        |                                                   |
        +---------------------------------------------------+
                     next of last node points to head
```

**Why use a circular linked list?**

The project requirement is to store and display the course catalogue in a circular manner. The list has no true end, so the course chain can be printed as a loop:

`Course A -> Course B -> Course C -> back to Course A`

**How traversal stops:**

Because the list is circular, a traversal cannot wait for `None`. Instead, it stops when the current node is the head again:

```python
current = self.head
while True:
    # visit the node
    current = current.next
    if current is self.head:
        break
```

The first node points to itself when the list has only one course. This keeps the circular property even for a one-item list.

### 5.2 Queue

Each `Course` owns a `Queue` object for its waitlist. The queue is implemented with linked `WaitlistNode` objects:

```text
front                                          rear
  |                                              |
  v                                              v
+---------+      +---------+      +---------+
| Rohan   | ---> | Isha    | ---> | Aarav   |
+---------+      +---------+      +---------+
```

- `front` points to the next student to be promoted.
- `rear` points to the most recent student who joined.
- `enqueue()` adds at the rear.
- `dequeue()` removes from the front.

This gives **FIFO** behavior: First In, First Out.

**Why use a queue?**

A waitlist should be fair. The student who joined first should get the first open seat. A stack would reverse the order, but a queue preserves arrival order.

### 5.3 Time Complexity

| Operation | Complexity | Reason |
|---|---|---|
| Traverse/display all courses | O(n) | Visits each course node once |
| Add a course to the list | O(n) | Finds the last node before insertion |
| Find a course | O(n) | Linear search through the list |
| Enqueue a waitlisted student | O(1) | Uses the rear pointer |
| Dequeue the next student | O(1) | Uses the front pointer |
| Search for a student in a waitlist | O(k) | Checks up to `k` waitlist nodes |
| Remove an enrolled student | O(m) | Scans the enrolled student list |
| Promote a waitlisted student | O(1) | Removes the queue front |

`n` = number of courses, `k` = waitlist length, and `m` = number of enrolled students.

---

## 6. Code Map by LOC

> **LOC** means **lines of code**. The ranges below refer to the current `main.py` (402 lines). If you edit the file, the line numbers may shift, so use the class or function names as a backup reference.

### 6.1 Top-level code map

| LOC | Code section | What it does |
|---:|---|---|
| 1-12 | Module docstring | Explains the project and identifies the two main data structures. |
| 15-20 | `CourseNode` | Node for the circular linked list; stores one course and a `next` pointer. |
| 23-114 | `CircularLinkedList` | Builds, searches, traverses, and displays the course catalogue. |
| 117-122 | `WaitlistNode` | Node for the waitlist queue; stores one student name and a `next` pointer. |
| 125-199 | `Queue` | Custom FIFO queue with front/rear pointers, enqueue, dequeue, size, contains, and names. |
| 202-242 | `Course` | Stores a course's name, capacity, enrolled students, and waitlist. |
| 245-251 | `create_course_list()` | Creates the three sample courses and inserts them into the circular list. |
| 254-292 | `register_for_course()` | Handles registration, duplicate checks, and full-course waitlisting. |
| 295-319 | `check_waitlist()` | Displays a course's enrollment and FIFO waitlist. |
| 322-359 | `drop_course()` | Removes an enrolled student and promotes the queue front if possible. |
| 362-370 | `show_menu()` | Prints the five CLI menu options. |
| 373-395 | `main()` | Starts the program, loops through menu choices, and handles exit. |
| 398-402 | Entry point | Runs `main()` and catches `KeyboardInterrupt` (`Ctrl+C`). |

### 6.2 Circular linked list methods

| LOC | Method | What it does |
|---:|---|---|
| 36-37 | `CircularLinkedList.__init__()` | Sets `head` to `None` for an empty list. |
| 39-55 | `add_course()` | Inserts a new course at the end; the new node points back to the head. |
| 57-71 | `all_courses()` | Traverses the circle and returns all courses in order. |
| 73-89 | `find_course()` | Searches by course name, ignoring uppercase/lowercase differences. |
| 91-114 | `display_courses()` | Prints the circular chain and each course's enrollment/waitlist status. |

### 6.3 Queue methods

| LOC | Method | What it does |
|---:|---|---|
| 134-137 | `Queue.__init__()` | Initializes `front`, `rear`, and the queue size. |
| 139-150 | `enqueue()` | Adds a student at the rear; handles both empty and non-empty queues. |
| 152-164 | `dequeue()` | Removes and returns the student at the front. |
| 166-170 | `peek()` | Returns the first student without removing them. |
| 172-173 | `is_empty()` | Reports whether the queue has no students. |
| 175-176 | `size()` | Returns the number of waiting students. |
| 178-188 | `contains()` | Checks whether a student is already in the waitlist. |
| 190-199 | `names()` | Returns all waitlisted students in FIFO order. |

### 6.4 Course methods

| LOC | Method | What it does |
|---:|---|---|
| 205-209 | `Course.__init__()` | Creates the student list, waitlist queue, and seat capacity. |
| 211-212 | `is_full()` | Returns `True` when enrollment has reached capacity. |
| 214-215 | `available_seats()` | Calculates the number of remaining seats. |
| 217-219 | `has_student()` | Checks whether a student is already enrolled. |
| 221-222 | `add_student()` | Adds a student to the course. |
| 224-232 | `remove_student()` | Finds and removes an enrolled student by name. |
| 234-242 | `waitlist_position()` | Returns a student's 1-based queue position. |

---

## 7. Function Reference

### `create_course_list()`

Creates the `CircularLinkedList` and adds:

- `Course("Python Basics", capacity=2)`
- `Course("Data Structures", capacity=2)`
- `Course("Web Development", capacity=2)`

This function is the starting point for the course catalogue.

### `register_for_course(course_list)`

Prompts for:

1. Student name.
2. Course name.

It then checks, in order:

1. Is the name empty?
2. Does the course exist?
3. Is the student already enrolled?
4. Is the course full?
5. If full, is the student already waiting?

If the course has room, the student is enrolled immediately. If it is full, the student is added to the queue and the program prints their position.

### `check_waitlist(course_list)`

Prompts for a course name and shows:

- Enrollment count.
- Waitlist size and student positions.
- Whether the course is full or has open seats.

### `drop_course(course_list)`

Prompts for a student name and course name. If that student is enrolled, they are removed. If the waitlist contains another student, the front of the queue is automatically enrolled in the newly opened seat.

### `show_menu()`

Prints the main menu. The first two options match the core project requirements. Option 3 checks the waitlist, and option 4 lets you demonstrate what happens when a seat becomes available.

### `main()`

Creates the course catalogue and runs the main menu loop until the user selects Exit.

---

## 8. Example Walkthrough

Suppose the waitlist is being tested for **Python Basics**, which has 2 seats.

### Step 1: Register two students

```text
Enter student name: Aarav
Enter course name: Python Basics
Success! Aarav registered for Python Basics.
Seats remaining: 1

Enter student name: Meera
Enter course name: Python Basics
Success! Meera registered for Python Basics.
Seats remaining: 0
```

The course is now full: `2/2`.

### Step 2: Register two more students

```text
Enter student name: Rohan
Enter course name: Python Basics
Python Basics is full. Rohan joined the waitlist.
Waitlist position: 1
```

```text
Enter student name: Isha
Enter course name: Python Basics
Python Basics is full. Isha joined the waitlist.
Waitlist position: 2
```

The waitlist is now:

```text
1. Rohan
2. Isha
```

### Step 3: Check the waitlist

The menu option **Check Waitlist Status** prints:

```text
Course: Python Basics
Enrolled: 2/2
Waitlist (first person is next in line):
  1. Rohan
  2. Isha
```

### Step 4: Drop a student

Dropping Aarav opens a seat:

```text
Aarav dropped Python Basics.
Seat opened! Rohan was promoted from the waitlist and is now enrolled in Python Basics.
```

Rohan was at the front of the queue, so Rohan gets the seat. Isha remains at position 1 for the next opening. This demonstrates the required FIFO behavior.

### Step 5: View courses

The circular display looks like:

```text
Python Basics -> Data Structures -> Web Development -> back to Python Basics
```

The course details show the updated enrollment and waitlist counts.

---

## 9. Testing Checklist

These cases were tested manually:

- [x] View courses with no registrations.
- [x] Register a student in an available course.
- [x] Fill a course to capacity.
- [x] Add multiple students to a full course's waitlist.
- [x] Show correct waitlist positions.
- [x] Prevent duplicate registration.
- [x] Prevent the same student from joining a waitlist twice.
- [x] Drop an enrolled student.
- [x] Automatically promote the first waitlisted student.
- [x] Keep the remaining waitlist order correct after promotion.
- [x] Reject an invalid course name.
- [x] Reject an empty student name.
- [x] Reject an invalid menu choice.
- [x] Exit cleanly with option 5.
- [x] Handle `Ctrl+C` without a traceback.

---

## 10. Presentation Notes

### 30-second introduction

> This is a Student Course Registration System written in Python. It uses a circular linked list to store and display the course catalogue, and a custom FIFO queue to manage each course's waitlist. A course has two seats. When it is full, new students join the waitlist. When an enrolled student drops, the first student in the queue is promoted automatically.

### Key points to explain

1. **Circular Linked List**
   - The last course node points back to the first node.
   - This supports the circular course display required by the project.
   - Traversal stops when the loop returns to `head`.

2. **Queue**
   - Each course has its own waitlist.
   - `enqueue()` adds to the rear.
   - `dequeue()` removes from the front.
   - FIFO order makes the waitlist fair.

3. **Registration**
   - The course is searched in the circular linked list.
   - A full course sends the student to the queue.
   - The program prints the student's queue position.

4. **Drop and promotion**
   - Removing an enrolled student creates a free seat.
   - The program immediately dequeues the first waitlisted student.
   - That student is added to `students`, so the seat is not left open while someone is waiting.

5. **Design choices**
   - The enrolled students are stored in a Python list for simplicity.
   - The important data structures required by the project, the circular linked list and the queue, are implemented manually.
   - There are no external dependencies.

### Possible professor questions

**Q: Why is a circular linked list useful here?**
A: It represents the course catalogue as a continuous loop, which is exactly how the courses are displayed: after the last course, the sequence returns to the first course.

**Q: How do you know when to stop traversing a circular linked list?**
A: The loop stops when `current is self.head` again. There is no `None` at the end.

**Q: Why not use `collections.deque`?**
A: The project requires the queue to be implemented from scratch, so it uses custom linked `WaitlistNode` objects with `front` and `rear` pointers.

**Q: What happens if a course is full?**
A: The student is enqueued at the rear of that course's waitlist. The program reports their 1-based position.

**Q: What happens when someone drops?**
A: The enrolled student is removed. If the waitlist is not empty, the front student is dequeued and enrolled in the course.

**Q: Does a new student ever jump ahead of the waitlist?**
A: No. A new registration is only enrolled directly when the course has an open seat. If it is full, the student joins the rear of the queue.

**Q: What is the queue's time complexity?**
A: Enqueue and dequeue are O(1) because the queue keeps direct `rear` and `front` references.

---

## 11. Limitations and Future Improvements

### Current limitations

- Data is not saved between runs.
- Each course has a fixed capacity of 2 seats.
- A student cannot cancel their own waitlist entry.
- There is no login or student ID system; names are used as identifiers.
- The enrolled-student collection uses a Python list rather than a custom linked structure.
- Only one student can be registered per interaction.

### Possible extensions

- Save courses and registrations to a file or database.
- Add an admin menu for creating courses and changing capacity.
- Add student IDs and login.
- Add waitlist cancellation.
- Add course schedules, timings, and prerequisites.
- Use a custom linked list for enrolled students as well.
- Add automated unit tests for the queue and circular linked list.

---

## Project Structure

```text
student-course-registration/
|-- main.py       # Complete Python program
`-- README.md     # Project documentation
```
