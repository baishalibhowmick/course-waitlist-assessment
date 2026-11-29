# AI Usage Record

## Tools Used

- GitHub Copilot Agent in Visual Studio Code was attempted for engineering assistance.
- ChatGPT was used for implementation guidance, test development, troubleshooting, and documentation.

## AI-Assisted Activities

- Breaking the assessment into a bounded implementation.
- Developing enrollment, dropping, and FIFO promotion logic.
- Identifying edge cases and designing unit tests.
- Troubleshooting the development environment.
- Preparing design and setup documentation.

## Prompt Summary and Decisions

| Activity | AI Contribution | Decision |
|---|---|---|
| Task breakdown | Suggested a minimal Python service and focused tests. | Accepted |
| Implementation | Suggested enrollment, drop, duplicate prevention, and FIFO promotion logic. | Reviewed and used as a starting point |
| Testing | Suggested tests for prerequisites, capacity, duplicates, drops, and promotion. | Reviewed and implemented |
| Troubleshooting | Suggested alternatives when the VS Code terminal failed. | Used Windows Command Prompt |
| Documentation | Suggested assumptions, invariants, limitations, and setup instructions. | Edited to keep documentation concise |

## Copilot Agent Experience

Copilot Agent was attempted in VS Code, but technical connection and initialization issues prevented successful assistance during the initial implementation attempts.

## Verification

Tests were executed locally using Python's unittest framework:

```bash
py -m unittest discover -s tests -v
```

The initial implementation passed 12 tests.

Final verification results will be updated after testing the final code version.

## Independent Review

The implementation was reviewed against the assessment requirements, including capacity limits, duplicate prevention, prerequisites, FIFO promotion, invalid requests, and repeated drops.

AI suggestions were reviewed and verified through local test execution rather than accepted without validation.
