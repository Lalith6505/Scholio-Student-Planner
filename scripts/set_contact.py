#!/usr/bin/env python3
"""Puts your public support email into the website pages.
Usage (from the project root):   python scripts/set_contact.py you@example.com
Run it once before publishing the privacy-policy-site folder."""
import sys, pathlib
if len(sys.argv) != 2 or "@" not in sys.argv[1]:
    sys.exit("Usage: python scripts/set_contact.py you@example.com")
n = 0
for p in pathlib.Path(__file__).resolve().parent.parent.joinpath("privacy-policy-site").glob("*.html"):
    t = p.read_text(encoding="utf-8")
    if "__CONTACT_EMAIL__" in t:
        p.write_text(t.replace("__CONTACT_EMAIL__", sys.argv[1]), encoding="utf-8"); n += 1
print("updated", n, "page(s)")
