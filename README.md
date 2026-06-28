# dynamo/log-report

A Terminal-Bench 2 (Harbor) task.

## Task
Parse an Apache Combined Log Format access log into a small JSON summary report.

## Structure
```
log-report/
├── task.toml               # TB2 task manifest
├── instruction.md          # Agent instructions
├── environment/
│   ├── Dockerfile          # Agent image (pinned base, no solution leaked)
│   └── access.log          # Input log file
├── solution/
│   └── solve.py            # Reference oracle solution
└── tests/
    ├── test.sh             # Verifier entrypoint (runs pytest)
    └── test_outputs.py     # Pytest checks, one per success criterion
```

## Running locally
```bash
# Oracle should pass (reward=1)
harbor run -p log-report -a oracle

# No-op agent must fail (reward=0)
harbor run -p log-report --agent nop
```
