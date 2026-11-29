# AI-Assisted Engineering Record

## 1. Objective

AI assistance was used during the development of the Course Waitlist Management service to support requirement analysis, technical planning, implementation guidance, test design, troubleshooting, code review, and documentation.

AI suggestions were reviewed against the assessment requirements before being incorporated into the solution.


## 2. AI Tools and Agents Used

| Tool / Agent | Purpose | Outcome |
|---|---|---|
| GitHub Copilot Agent – Visual Studio Code | Attempted to use an IDE-based coding agent for implementation assistance. | Encountered model compatibility, connection, and initialization issues. These technical issues prevented the agent from completing a usable implementation during this assessment. |
| ChatGPT | Requirement analysis, implementation guidance, test design, code review, troubleshooting, and documentation. | Used as an engineering assistant. Suggestions were reviewed and selectively applied. |

**Transparency note:** GitHub Copilot Agent was attempted but did not successfully generate the implementation. ChatGPT also contributed to the development process and is included in this record.

## 3. Representative AI Prompts and Agent Interactions

The following are refined representations of the engineering prompts and requests used during development. They describe the intent of the interactions rather than claiming to be verbatim conversation transcripts.

### Prompt 1 – Requirement Analysis and Technical Planning

"Act as a senior software engineer. Analyze the course enrollment and waitlist requirements. Identify functional requirements, business rules, edge cases, assumptions, and acceptance criteria. Recommend a minimal implementation approach that satisfies the requirements without introducing unnecessary architecture or dependencies."

**AI contribution:** Organized the assessment into business rules, service responsibilities, validation requirements, and test scenarios.

**Decision:** Used the analysis to define the implementation scope and development plan.

### Prompt 2 – Service Design and Implementation

"Design a small, maintainable course enrollment service for a single course offering. Implement enrollment, dropping, prerequisite validation, duplicate prevention, and FIFO waitlist promotion. Use an in-memory approach and clear method responsibilities. Ensure invalid requests do not modify existing state."

**AI contribution:** Provided implementation guidance for the `CourseService` class and its enrollment, drop, promotion, and status operations.

**Decision:** Reviewed and adapted the implementation to the assessment scope.

### Prompt 3 – Edge Cases and Business Rule Handling

"Review the enrollment and waitlist logic against the requirements. Consider full capacity, duplicate enrollment, duplicate waitlist requests, prerequisite failures, invalid learner IDs, repeated drops, and ineligible learners during FIFO promotion. Identify potential state-integrity issues."

**AI contribution:** Highlighted important edge cases and the need for consistent validation and promotion behavior.

**Decision:** Applied relevant validation and waitlist-handling improvements.

### Prompt 4 – Unit Test Design

"Act as a test engineer. Develop focused Python unittest cases for the course enrollment service. Map the tests to the business requirements and cover successful enrollment, full capacity, duplicate requests, prerequisite validation, FIFO promotion, ineligible waitlist entries, invalid drops, and capacity constraints. Avoid redundant tests."

**AI contribution:** Suggested test scenarios and assertions for the service behavior.

**Decision:** Reviewed the test cases and retained a focused suite of 17 tests.

### Prompt 5 – Code Review and Quality Assessment

"Review the service implementation as a senior engineer conducting a hiring-assessment code review. Evaluate correctness, readability, input validation, duplicate prevention, FIFO behavior, state integrity, and alignment with the stated scope. Identify only meaningful improvements and avoid overengineering."

**AI contribution:** Provided implementation feedback and identified areas to verify through tests and documentation.

**Decision:** Incorporated relevant improvements while keeping the solution small and maintainable.

### Prompt 6 – Development Environment Troubleshooting

"Help diagnose the local development environment issues preventing execution of Python tests through the IDE terminal. Recommend a reliable way to run the test suite on Windows and verify the results."

**AI contribution:** Suggested using Windows Command Prompt and Python's built-in unittest discovery command.

**Decision:** Used Command Prompt to execute the tests locally.

### Prompt 7 – Technical Documentation

"Prepare concise engineering documentation for this implementation. Include the solution overview, design decisions, business rules, assumptions, limitations, test execution instructions, and AI-assisted development record. Ensure the documentation accurately reflects the implemented solution."

**AI contribution:** Drafted the README, design specification, and AI usage record.

**Decision:** Reviewed and edited the documentation to match the implementation.

## 4. Key Engineering Decisions

### Technology Selection

Python was selected because no starter project was supplied and the assessment permits a small standalone service using an in-memory store.

### Service Design

A single `CourseService` class manages the enrollment list, waitlist, and course capacity. The implementation keeps responsibilities focused and avoids unnecessary layers.

### Waitlist Policy

The waitlist follows FIFO ordering. If a learner at the front is no longer eligible during promotion, that learner is skipped and removed. The next eligible learner is considered.

### Input Validation

The service validates:
- Positive integer course capacity.
- Non-empty learner IDs.
- Boolean prerequisite status.
- Duplicate enrollment and waitlist requests.
- Invalid and repeated drop requests.

### Scope Management

A database, frontend, authentication, external prerequisite integration, and configurable policy engine were not introduced because they are outside the requested assessment scope.

## 5. Review of AI Suggestions

AI suggestions were treated as recommendations rather than automatically accepted.

- Implementation suggestions were checked against the assessment requirements.
- Test scenarios were reviewed against the expected business behavior.
- The ineligible-waitlist test simulates a prerequisite status change after a learner has joined the queue.
- Unnecessary features and additional infrastructure were excluded.
- Documentation was adjusted to reflect the actual implementation and its limitations.

## 6. Verification Evidence

The implementation is tested using Python's built-in `unittest` framework.

**Command executed from the project root:**

```bash
py -m unittest discover -s tests -v
```

**Local verification result: 17 tests passed, with zero failures.**

The test suite covers:

- Enrollment when seats are available.
- Waitlist entry when the course is full.
- Duplicate enrollment and waitlist requests.
- Prerequisite failure and invalid prerequisite status.
- FIFO promotion.
- Skipping ineligible waitlisted learners.
- Invalid and repeated drops.
- Invalid learner IDs.
- Course capacity validation and capacity limits.
- Whitespace normalization.
- State integrity after invalid operations.

The final terminal output should be retained as verification evidence. 
Test implementation: tests/test_course_service.py

## 7. Limitations

- GitHub Copilot Agent could not provide usable implementation assistance because of environment and connection issues.
- The implementation uses in-memory storage, so data is lost when the application exits.
- The service supports one course offering.
- Thread safety and concurrent enrollment are not implemented.
- Prerequisite verification is supplied by the caller rather than an external system.
- No frontend, database, authentication, or external integrations are included.

## 8. Final Reflection

The development process focused on translating the assessment requirements into a small, testable service.

AI assistance supported requirement analysis, implementation planning, test design, troubleshooting, and documentation. Suggestions were reviewed against the assessment requirements, and the final implementation was verified locally using automated tests.

The emphasis was on correctness, maintainability, appropriate scope, and verification rather than introducing unnecessary complexity.