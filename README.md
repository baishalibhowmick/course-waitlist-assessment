# Course Waitlist

Python implementation of enrollment, dropping, and FIFO waitlist promotion for one course offering.

## Features

- Enrollment when capacity is available
- Waitlisting when the course is full
- Prerequisite validation
- Duplicate prevention
- Drop and FIFO promotion
- Skipping ineligible waitlisted learners
- Automated unit tests

## Requirements

Python 3.8+  
No external dependencies.

## Run Tests

From the project root:

```bash
py -m unittest discover -s tests -v
```

## Example

```python
from src.course_service import CourseService

course = CourseService(capacity=2)

course.enroll("A")
course.enroll("B")
course.enroll("C")

print(course.get_status())
course.drop("A")
print(course.get_status())
```

## Policy

Eligible learners join the waitlist in FIFO order. Ineligible learners are skipped and removed during promotion.

## Limitations

In-memory storage, one course offering, and no concurrency control or external prerequisite verification.
