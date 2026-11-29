# Course Waitlist – Design Specification

## 1. Scope

This implementation provides enrollment, dropping, and waitlist promotion for one course offering.

It is a small Python service with an in-memory data store. It does not include a user interface, database, authentication, or course catalog.

## 2. Service Boundary

`CourseService` is responsible for:

- Validating learner IDs and prerequisite status.
- Enrolling eligible learners when capacity is available.
- Adding eligible learners to a waitlist when the course is full.
- Preventing duplicate enrollment and waitlist entries.
- Dropping enrolled learners.
- Promoting eligible waitlisted learners when a seat opens.
- Returning enrollment state through `get_status()`.

## 3. Data Model

The service maintains:

- `capacity`: maximum number of enrolled learners.
- `enrolled`: list of learner IDs.
- `waitlist`: FIFO list of learner records.

A waitlist record contains a learner ID and prerequisite status.

## 4. Assumptions and Policies

- Capacity is a positive integer.
- Learner IDs are non-empty strings.
- Prerequisites are represented by a Boolean value.
- A learner must satisfy prerequisites to enroll or join the waitlist.
- A learner may be enrolled only once.
- A learner may appear on the waitlist only once.
- Waitlist ordering is first-in, first-out.
- If a waitlisted learner becomes ineligible before promotion, that learner is removed and skipped. The next eligible learner is considered.
- Dropping a learner who is not enrolled returns a clear result without modifying state.
- Dropping an enrolled learner creates a seat and triggers promotion immediately.

## 5. Invariants

- Enrolled count never exceeds capacity.
- No duplicate learner IDs exist in enrollment.
- No duplicate learner IDs exist in the waitlist.
- Ineligible learners are not enrolled.
- Enrollment and waitlist state are not modified by invalid requests.
- Promotion follows FIFO order among eligible waitlisted learners.

## 6. API

### `enroll(learner_id, prerequisite_met=True)`

Returns a descriptive result indicating success, waitlisting, duplicate enrollment, prerequisite failure, or invalid input.

### `drop(learner_id)`

Removes an enrolled learner, promotes the next eligible learner, and returns a result. Invalid or repeated drops do not change state.

### `get_status()`

Returns a snapshot containing capacity, enrolled learners, and waitlisted learner IDs.

## 7. Persistence and Concurrency

The service uses in-memory Python lists. Data is lost when the application exits.

The implementation is single-process and is not thread-safe. It does not include locking or transactions. If used in a concurrent production environment, enrollment, drop, and promotion would require atomic operations, transaction boundaries, or locking to protect capacity and FIFO consistency.

## 8. Tradeoffs and Limitations

The in-memory store keeps the implementation small and easy to test. It is appropriate for this assessment prototype but not production persistence.

Prerequisite status is supplied by the caller rather than integrated with an academic records system.

The service handles one course offering and has no authentication, registration periods, cancellation deadlines, or multi-course scheduling.

## 9. Verification

Automated tests cover available capacity, full capacity, duplicate enrollment, duplicate waitlist requests, prerequisite failure, FIFO promotion, ineligible learner skipping, invalid learner IDs, invalid prerequisite status, invalid capacity, and invalid or repeated drops.

Tests are run using:

`py -m unittest discover -s tests -v`
