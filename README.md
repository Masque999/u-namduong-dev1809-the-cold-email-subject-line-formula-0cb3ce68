# The Cold-Email Subject Line Formula

A tiny deterministic program that writes one reusable fill-in cold-email
subject-line formula plus one filled example (under 40 words total) to
`entry.txt` in the output directory.

The formula uses five obvious slots — name, trigger, peer, result and
time — and the example fills each one with a concrete detail a busy
stranger can judge at a glance.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Without `MAKEFUN_OUTPUT_DIR` set, the program writes to `/output`.
It verifies the word and character limits, then reads the file back
and checks it matches before exiting.
