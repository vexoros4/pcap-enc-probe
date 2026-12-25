import sys, urllib.request
quiet = "-q" in sys.argv
url = [a for a in sys.argv[1:] if a != "-q"][0]
data = urllib.request.urlopen(url, timeout=10).read()
try:
    data.decode("utf-8")
    enc = "utf-8"
except UnicodeDecodeError:
    enc = "latin-1"
if not quiet:
    print(f"bytes={len(data)} encoding={enc}")