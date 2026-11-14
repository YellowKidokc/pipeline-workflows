"""Negative control for destination paths. Every tool that writes or moves imports this.

Catches the 2026-11-06 failure: a network destination (\\\\192.168.2.50\\...) lost one leading backslash on its way
through a shell and became a LOCAL folder, C:\\192.168.2.50\\... . Python happily created 721 folders there.
"""
from __future__ import annotations

import re
from pathlib import PureWindowsPath

LOST_UNC = re.compile(r"^[A-Za-z]:\\+(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\\")
ROOTED_IP = re.compile(r"^\\(?!\\)(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\\")


class PathGuardError(ValueError):
    pass


def check(path: str | PureWindowsPath, *, network_intended: bool | None = None) -> str:
    """Return the path unchanged if safe; raise PathGuardError on a probable lost UNC prefix.
    A drive-letter path whose first folder looks like an IPv4 address is always refused, because no
    real local layout here uses that, while a mangled \\\\IP\\share path produces exactly that shape."""
    s = str(path)
    for pattern in (LOST_UNC, ROOTED_IP):
        m = pattern.match(s)
        if m:
            raise PathGuardError(
                f"STOP: probable lost UNC prefix in {s!r}. Did you mean \\\\{m.group(1)}\\...? "
                "Correct the destination to the network form before writing anything.")
    if network_intended and not s.startswith("\\\\"):
        raise PathGuardError(f"STOP: a network destination was intended but {s!r} is not a \\\\server\\share path.")
    return s


if __name__ == "__main__":
    for bad in (r"C:\192.168.2.50\h_hp\Desktop\X", "\\192.168.2.50\\h_hp\\Desktop"):
        try:
            check(bad)
            print("NOT CAUGHT:", bad)
        except PathGuardError as exc:
            print("caught:", exc)
    print("ok:", check(r"\\192.168.2.50\h_hp\Desktop\THEOPHYSICS_VAULT", network_intended=True))
    print("ok:", check(r"C:\Users\David\Documents"))
