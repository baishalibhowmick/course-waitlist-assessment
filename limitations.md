
# Limitations and Follow-up Risks

## Current Limitations

1. **In-memory storage**
   Enrollment and waitlist data are lost when the process stops.

2. **No concurrency control**
   Simultaneous enrollment and drop requests are not protected by
   locks or database transactions. Race conditions are possible.

3. **Single course offering**
   The service supports one course offering only.

4. **Simplified prerequisite handling**
   Prerequisite status is passed as a Boolean input. No academic
   records or prerequisite verification system is integrated.

5. **No persistence or audit history**
   The service does not retain registration history or record
   who performed an action.

6. **Simple return messages**
   Methods return strings describing the outcome. A larger
   application could benefit from structured result objects
   containing status codes and messages.

7. **Waitlist eligibility changes**
   The service assumes a waitlisted learner's eligibility can
   change. The promotion logic handles an ineligible learner by
   skipping and removing them.

## Potential Follow-up Improvements

- Add persistence if required by the application.
- Add transactional or locking protection for concurrent requests.
- Introduce structured responses.
- Integrate prerequisite verification with an authoritative source.
- Add logging and audit history.
- Add integration tests if persistence or external systems are introduced.

These improvements are intentionally outside the scope of this assessment.
