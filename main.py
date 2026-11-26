"""Deadpan Forecasts for Cities That Do Not Exist.

Writes one fixed, original deadpan weather line for an invented city
to <output>/entry.txt. Stdlib only, no network, deterministic.
"""
import os
import sys

MAX_CHARS = 160


class ForecastEntry:
    CITY = "Quibblewick"

    def text(self):
        return (
            "Tonight in " + self.CITY + ": rain, 14 degrees, and a 90% "
            "chance the moon files a noise complaint against the thunder."
        )

    def check(self, line):
        if not isinstance(line, str):
            return False
        if line == "" or line.strip() == "":
            return False
        if len(line) > MAX_CHARS:
            return False
        if "\n" in line or "\r" in line:
            return False
        if any(ord(ch) < 32 for ch in line):
            return False
        return True

    def emit(self, out_dir):
        line = self.text()
        if not self.check(line):
            return 1
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
        return 0


if __name__ == "__main__":
    sys.exit(ForecastEntry().emit(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
