# One Instant Noodle Pack, One Genius Upgrade

Local entry source featuring one upgrade: brown butter.

The grader runs the root entrypoint with Python 3.13:

```sh
python3 -P -s /bot/main.py
```

At runtime, main.py creates /output if needed and creates or overwrites the
absolute file /output/entry.txt with exactly one English plain-text sentence
of fewer than 180 characters, encoded as UTF-8 with no trailing newline.
The grader reads this file, not stdout. The program prints nothing and uses
only Python's standard library. The runtime must permit writing to /output.

This source has not been submitted to the platform.

No tests or validation commands were run. No kit CLI or scripts were run.

License: MIT; see LICENSE.
