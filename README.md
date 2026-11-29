# Course Waitlist Management

## Overview

A small Python service that manages enrollment and a FIFO waitlist for one course offering.

## Features

- Enroll learners when seats are available.
- Add eligible learners to the waitlist when the course is full.
- Prevent duplicate enrollment and waitlist requests.
- Validate learner IDs and prerequisite status.
- Promote the earliest eligible waitlisted learner when an enrolled learner drops.
- Skip and remove ineligible learners during promotion.
- Return clear results for invalid and repeated drop requests.

## Project Structure

```text
AI Assessment Registration/
├── src/
│   └── course_service.py
├── tests/
│   └── test_course_service.py
├── docs/
│   ├── design-spec.md
│   └── ai-usage.md
├── README.md
└── .gitignore
```

## Requirements

- Python 3.8 or later
- No external Python packages required

## Run the Tests

From the project root, run:

```bash
py -m unittest discover -s tests -v
```

The test suite contains 17 tests covering enrollment, capacity, duplicate requests, prerequisites, FIFO promotion, ineligible waitlisted learners, invalid requests, and state integrity.

## Design Policy

The waitlist follows FIFO order. If a learner at the front is no longer eligible, that learner is skipped and removed from the waitlist, and the next eligible learner is considered.

## Limitations

- Supports one course offering.
- Uses in-memory storage; data is not persisted after the application exits.
- Does not include authentication, a frontend, database integration, or external prerequisite verification.
- The implementation is intended for a single-process demonstration and does not provide concurrent access control.

See [Design Specification](docs/design-spec.md) and [AI Usage Record](docs/ai-usage.md) for further details.