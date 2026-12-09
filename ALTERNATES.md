# Backup rules (not submitted)

The submitted rule is the one `main.py` writes to `/output/entry.txt`.
These two were drafted as spares and are kept here for reference only.

1. "If a test passes alone but fails in the suite, suspect shared state: reset it between tests, isolate the failure, and the flaky bug will name its own cause."

2. "When a bug only appears in production, diff the environments first: the code is usually innocent, and the config, data, or version that differs is the culprit."
