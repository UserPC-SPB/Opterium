"""resilient_batch.py — reference pattern for crash-proof AI batch tool-calls.

Principles (each maps to a real failure from the 2026-12-15 cube_v6 benchmark):
1. PER-ITEM ISOLATION   - every call wrapped; one bad item never kills the batch.
2. DETERMINISTIC ID     - id = packet index + tool name (stable across runs, no counters).
3. STREAMING JOURNAL    - every result appended to JSONL immediately; a hard crash
                          loses nothing already completed (phase-3 lesson: in-memory dict lost).
4. SINGLE CLASSIFIER    - verdict computed by one tested function (smoke mislabel lesson).
5. HEALTH PROBE/RESPAWN - session checked before each item; dead server -> respawn + retry item.
6. REPAIR LEDGER        - failed ids carry machine-readable error classes; repair rules
                          rebuild args automatically, retried ONCE (attempt cap), then terminal.
"""
import json, os, queue, re, subprocess, threading, time

EXE = r"D:\cube_v6\dist\cube_v6\cube_v6.exe"
BD  = r"C:\Users\eccoa\Desktop\benchmark_data"

# ---------- session ----------
class Sess:
    def __init__(self):
        self.p = subprocess.Popen([EXE], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=0)
        self.Q = queue.Queue()
        threading.Thread(target=lambda: [self.Q.put(l.rstrip("\n")) for l in self.p.stdout], daemon=True).start()
        self._send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                    "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                               "clientInfo": {"name": "resilient", "version": "1"}}})
        self._wait_id(1, 10)
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
    def _send(self, obj):
        self.p.stdin.write(json.dumps(obj) + "\n"); self.p.stdin.flush()
    def alive(self):
        return self.p.poll() is None
    def _wait_id(self, wid, timeout=20):
        end = time.time() + timeout
        while time.time() < end:
            try: ln = self.Q.get(timeout=max(0.1, end - time.time()))
            except queue.Empty: return None
            if not ln.strip(): continue
            try: m = json.loads(ln)
            except Exception: continue
            if m.get("id") == wid: return m          # id-gated: stale lines ignored
        return None
    def call(self, name, args, rid):
        self._send({"jsonrpc": "2.0", "id": rid, "method": "tools/call",
                    "params": {"name": name, "arguments": args}})
        return self._wait_id(rid, 15)

# ---------- single verdict classifier ----------
def classify(r):
    if r is None:                      return "TIMEOUT"
    if r.get("error"):
        code = r["error"].get("code"); msg = str(r["error"].get("message", ""))
        if code == -32602 and "missing argument" in msg: return "MISSING_ARG"
        if code == -32601:                               return "NO_METHOD"
        return "RPC_ERR"
    res = r.get("result") or {}
    if res.get("isError"):             return "TOOL_ERR"
    return "OK"

def text_of(r):
    res = r.get("result") or {}
    return " ".join(c.get("text", "") for c in (res.get("content") or []))

# ---------- repair rules: machine-readable class -> rebuilt args ----------
def load_truth():
    ref = open(os.path.join(BD, "CUBE_V6_REFERENCE.md"), encoding="utf-8").read()
    out = {}
    for sec in re.split(r"^#### ", ref, flags=re.M):
        hm = re.match(r"`?([A-Za-z0-9_.]+)", sec)
        em = re.search(r"Example:\s*`([^`]+)`", sec)
        if hm and em: out[hm.group(1)] = em.group(1).strip()
    return out

def load_schemas():
    inv = json.load(open(os.path.join(BD, "phase1_inventory.json"), encoding="utf-8"))
    return {t["name"]: t for t in inv["tools"]}

TOOLS = load_schemas(); TRUTH = load_truth()

def rebuild_from_example(name):
    """Deterministic arg rebuild from the reference CLI example (positional + array-aware)."""
    if name not in TOOLS or name not in TRUTH:
        return None, ["unknown_tool"]
    cli = TRUTH.get(name, ""); toks = cli.split()[1:]
    sch = TOOLS[name].get("inputSchema", {}) or {}
    props = list((sch.get("properties") or {}).keys())
    req = list(sch.get("required") or [])
    args = {}; i = 0; done = False
    for k in req:
        t = ((sch["properties"].get(k) or {}).get("type") or "string")
        if t == "array" or k in ("v", "values", "args", "rest"):
            args[k] = toks[i:] if t == "array" else " ".join(toks[i:]); done = True; break
        if i < len(toks): args[k] = toks[i]
        i += 1
    if not done:
        opt = [k for k in props if k not in req]; rest = toks[len(req):]
        for j, k in enumerate(opt):
            if i + j < len(rest): args[k] = rest[j]
    missing = [k for k in req if k not in args]
    return (args, missing) if not missing else (None, missing)

# repairability is decided by error class + message content (see PASS 2)

def run_packet(packet, journal_path):
    """packet = [(id, tool, args), ...]. Returns ledger {id: terminal_status}."""
    jf = open(journal_path, "a", encoding="utf-8")
    sess = Sess(); sid = 1000; restarts = 0
    def attempt(item, args, n):
        nonlocal sess, sid, restarts
        iid, tool, _ = item
        if not sess.alive():
            try: sess.p.kill()
            except Exception: pass
            sess = Sess(); restarts += 1        # health probe -> respawn, retry item once
        rid = sid; sid += 1
        try:
            r = sess.call(tool, args, rid)
        except Exception as ex:
            rec = {"id": iid, "attempt": n, "kind": "SEND_FAIL", "ok": False, "snip": str(ex)[:80]}
            jf.write(json.dumps(rec, ensure_ascii=False) + "\n"); jf.flush()
            return ("SEND_FAIL", str(ex)[:100])
        if r is None:
            kind = "TIMEOUT"; snip = ""
        else:
            kind = classify(r)
            snip = (text_of(r) if not r.get("error") else str(r.get("error")))[:100]
        ok = kind == "OK"
        rec = {"id": iid, "attempt": n, "kind": kind, "ok": ok,
               "snip": snip}
        jf.write(json.dumps(rec, ensure_ascii=False) + "\n"); jf.flush()   # streaming persistence
        return (kind, snip)
    ledger = {}
    for item in packet:                                            # PASS 1: isolation everywhere
        iid, tool, args = item
        kind, msg = attempt(item, args, 1)
        ledger[iid] = {"status": "OK" if kind == "OK" else "FAILED", "kind": kind, "msg": msg}
    for item in packet:                                            # PASS 2: repair retry (cap=1)
        iid, tool, args = item
        if ledger[iid]["status"] == "OK": continue
        kind0 = ledger[iid]["kind"]; msg0 = ledger[iid].get("msg", "")
        repairable = (kind0 == "MISSING_ARG") or (kind0 in ("TOOL_ERR", "SEND_FAIL") and re.search(r"expected arguments|missing", msg0, re.I))
        if not repairable:
            ledger[iid] = {"status": "PERMANENT", "kind": kind0, "msg": msg0}   # permanent class -> no blind retry
            continue
        new_args, miss = rebuild_from_example(tool)
        if new_args is None:
            ledger[iid] = {"status": "UNRESOLVED", "kind": kind0, "why": "repair produced missing " + ",".join(miss)}
            continue
        kind, _ = attempt(item, new_args, 2)
        ledger[iid] = {"status": "OK" if kind == "OK" else "UNRESOLVED", "kind": kind,
                       "repaired_args": {k: str(v)[:30] for k, v in new_args.items()}}
    try: sess.p.kill()
    except Exception: pass
    jf.close()
    return ledger, restarts

# ---------- live demo with planted failures ----------
if __name__ == "__main__":
    jl = os.path.join(BD, "demo_journal.jsonl")
    if os.path.exists(jl): os.remove(jl)
    packet = [
        ("001:cubint.add",   "cubint.add",   {"a": "7", "b": "3"}),          # clean
        ("002:web.factors",  "web.factors",  {"n": "420"}),                  # clean
        ("003:doctor.all",   "doctor.all",   {}),                            # clean
        ("004:fourier.fft",  "fourier.fft",  {"n": "10"}),                   # PLANTED: missing v -> repair
        ("005:fourier.dft",  "fourier.dft",  {"n": "4"}),                    # PLANTED: missing v -> repair
        ("006:number.parse", "number.parse", {"literal": "abc!!"}),          # garbage input -> permanent-ish
        ("007:no.such.tool", "no.such.tool", {}),                            # PLANTED: unknown tool -> NO_METHOD permanent
        ("008:cubint.mul",   "cubint.mul",   {"a": "9"*40, "b": "8"*40}),    # domain reject -> TOOL_ERR class
    ]
    ledger, restarts = run_packet(packet, jl)
    stats = {}
    for iid, v in sorted(ledger.items()):
        stats[v["status"]] = stats.get(v["status"], 0) + 1
        print("%-18s %-9s %-12s %s" % (iid, v["status"], v["kind"], str(v.get("why") or v.get("repaired_args") or "")[:60]))
    print("LEDGER:", stats, "| session restarts:", restarts)
    print("journal lines:", sum(1 for _ in open(jl, encoding="utf-8")))
    json.dump({"ledger": ledger, "restarts": restarts},
              open(os.path.join(BD, "demo_ledger.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
