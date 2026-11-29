# Integration validation

- Original 1,001 archive files checked byte-for-byte against the uploaded V16 ZIP: all unchanged.
- `make test`: 3 integration test methods passed (five regression ranks across L1/L2/L3/L4, two L3 profiles, invalid-input cases, and wrong-prime/rank rejections).
- `make verify-example`: original independent Lehmer returned pi(2543568463)=123456789 and pi(2543568462)=123456788.
- `python -m sc_nth_prime 123456789 --level L1`: heuristic coordinate 2543576942. L2 single chart: exact 2543568463, 505002 counted updates; L4 native endpoint replay agrees, formal certificate false.
- Original V16 unit suite: see `validation/original_v16_tests.log`.
- No fresh research cycle, no 20-rank benchmark, no full integrated regression or new performance claim. V17–25 source and original later registry not accessible.
