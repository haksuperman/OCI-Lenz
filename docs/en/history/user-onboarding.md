# User onboarding and publication review

**English** · [한국어](../../history/user-onboarding.md)

This record documents the check on 2026-11-17 after PR #8. See the [current user guide](../USAGE.md) and [synthetic examples](../../../artifacts/ai-quality/README.en.md) for current behavior.

The audit covered publicly reachable Git history, working files, 5 distinct Draw.io files and 14 distinct PNGs, including compressed XML and PNG metadata. Sixteen commits and 177 distinct file contents were inspected. Customer identifiers, keys, tokens and local paths were checked against the publication set. No customer originals or credentials were found in that set. The history contained contributor contact metadata, which the contributor authorized for their own identity. The authorization did not extend to customer or third-party data or credentials. No history rewrite took place.

The project was built as a standalone wheel on macOS with Python 3.12, then installed into a fresh environment and run outside the clone. Package assets, setup checks, a synthetic Draw.io and PNG, AI review and replay, 113 tests and harness checks passed. OpenAI transport was tested with mocks. There were no actual OCI API calls during that review. Separate-user accounts, Linux PNG export, Windows, actual Hermes sessions and real OpenAI account calls remained untested.

For future CLI commits, authors may choose their GitHub-linked address or noreply address. GitHub web merge and local Git each use their own settings. Changes to settings apply prospectively. [GitHub commit email settings](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)
