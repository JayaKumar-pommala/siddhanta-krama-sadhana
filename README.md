# Siddhanta Cakra — Arbitrary Nth-prime determination

Local GitHub-ready GMLRA repository (integration release `0.1.0`, not SC V26). Given a valid rank N, find the exact P_N. Native determination only; modern references are independent. Current recovered source is R/R2 through V16; V17–25 archives must be imported before the repository can be considered historically complete. See [recovery status](historical/RECOVERY_STATUS.md).

## Build and use
Linux / WSL with Python 3.10+, GCC, G++, GNU Make. No network or third-party Python packages required for the active smoke tests.

```bash
make build
python -m sc_nth_prime 123456789 --level L1
python -m sc_nth_prime 123456789 --level L2
python -m sc_nth_prime 123456789 --level L3
python -m sc_nth_prime 123456789 --level L4
make test
make verify-example
```

L1 is a heuristic proposal, not an exact answer. L2 attempts a single exact native chart, returning unresolved if local repair cannot complete. L3 defaults to the recovered original V14 stable path; V16 split is explicit. L4 generates native endpoint evidence and permits independent native replay; the external Lehmer verifier runs only through a separate validation command. Endpoint evidence is not a succinct certificate. L3 is intended to resolve the declared bounded domain; exhaustive completeness over that domain has not been newly established. No automatic change of requested level or external fallback.

```python
from sc_nth_prime import determine
result = determine(123456789, level="L3", profile="stable")
print(result.prime)
```

See [architecture](ARCHITECTURE.md), [rules](RESEARCH_RULES.md), [ledger](MASTER_LEDGER.md), [dossier](dossiers/COMPLETE_DOSSIER.md), [all strategy decisions](dossiers/DECISION_REGISTER.md), [file inventory](FILE_TREE.txt). Historical source contains prior non-rank research as preserved dependencies only; it is not the active project objective.

No repository has been created, committed or pushed to GitHub. Choose a repository name and license before publishing. Suggested name: `siddhanta-cakra-nth-prime`. No license is inferred from the archive.
