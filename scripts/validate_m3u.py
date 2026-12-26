import glob, os, signal, sys
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
ok = missing = 0
for pl in sorted(glob.glob(sys.argv[1])):
    base = os.path.dirname(pl)
    for raw in open(pl):
        item = raw.strip()
        if not item or item.startswith("#"): continue
        if os.path.exists(os.path.join(base, item)): ok += 1
        else: missing += 1
print(f"ok={ok} missing={missing}")