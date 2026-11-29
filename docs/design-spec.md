# Design Specification – Course Waitlist

## 1. Scope

This implementation manages enrollment and waitlist promotion for one course offering.

It covers enrollment, dropping, prerequisite validation, duplicate prevention, and FIFO waitlist promotion.

## 2. Implementation

The solution uses Python and an in-memory `CourseService` class.

The service maintains:

- `capacity`: Maximum number of enrolled learners.
- `enrolled`: List of currently enrolled learner IDs.
- `waitlist`: FIFO list of eligible learners waiting for a seat.

### Main Operations

| Operation | Responsibility |
|---|---|
| `enroll()` | Validates a learner and enrolls them or adds them to the waitlist. |
| `drop()` | Removes an enrolled learner and triggers waitlist promotion. |
| `get_status()` | Returns the current course enrollment status. |

## 3. Business Rules

1. Course capacity must be a positive integer.
2. A learner ID must be a non-empty string.
3. A learner must satisfy prerequisites to enroll or join the waitlist.
4. A learner can be enrolled only once.
5. A learner can appear on the waitlist only once.
6. If seats are available, an eligible learner is enrolled immediately.
7. If the course is full, an eligible learner joins the end of the waitlist.
8. When an enrolled learner drops, the earliest eligible waitlisted learner is promoted.
9. Ineligible learners encountered during promotion are skipped and removed.
10. Invalid requests and repeated drops return clear results without changing the enrollment state.

## 4. State Integrity

The implementation maintains the following conditions:

- Enrolled learners never exceed course capacity.
- Duplicate enrollment and waitlist entries are prevented.
- Promotion follows FIFO order among eligible learners.
- Invalid operations do not corrupt existing enrollment state.
- `get_status()` returns a snapshot rather than exposing the service's enrollment lists directly.

## 5. Testing

The implementation is tested using Python's built-in `unittest` framework.

Run:

```bash
py -m unittest discover -s tests -v
```

The current test suite contains 17 tests covering the main business rules and invalid scenarios.

## 6. Assumptions and Limitations

- Prerequisite status is supplied to the service by the caller.
- The ineligible-waitlist test simulates a prerequisite status change after waitlisting.
- Data is held in memory and is not persisted.
- The implementation supports one course offering.
- Thread safety and concurrent enrollment are not implemented.
- No database, frontend, authentication, or external integrations are included.

These limitations are consistent with the small, standalone implementation scope.