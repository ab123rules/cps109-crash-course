"""Build index.html: verify every model solution with CPython, then inject content."""
import base64
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import content  # noqa: E402
import tracer  # noqa: E402

RUNNER_SRC = (HERE / "runner.py").read_text(encoding="utf-8")
runner_ns = {}
exec(RUNNER_SRC, runner_ns)
run_code = runner_ns["run_code"]


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return text


def md(src):
    out, para, items, rows = [], [], [], []
    lines = src.strip("\n").split("\n")
    i = 0

    def flush():
        nonlocal para, items, rows
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []
        if items:
            out.append("<ul>" + "".join("<li>" + inline(x) + "</li>" for x in items) + "</ul>")
            items = []
        if rows:
            head, body = rows[0], rows[1:]
            t = '<div class="table-wrap"><table><thead><tr>' + "".join("<th>" + inline(c) + "</th>" for c in head) + "</tr></thead><tbody>"
            for r in body:
                t += "<tr>" + "".join("<td>" + inline(c) + "</td>" for c in r) + "</tr>"
            out.append(t + "</tbody></table></div>")
            rows = []

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            flush()
            j = i + 1
            block = []
            while not lines[j].strip().startswith("```"):
                block.append(lines[j])
                j += 1
            out.append('<pre class="code"><code class="py">' + html.escape("\n".join(block), quote=False) + "</code></pre>")
            i = j + 1
            continue
        if not s:
            flush()
        elif s.startswith("## "):
            flush()
            out.append("<h3>" + inline(s[3:]) + "</h3>")
        elif s.startswith("!! "):
            flush()
            out.append('<div class="callout trap"><span class="callout-label">Trap</span><p>' + inline(s[3:]) + "</p></div>")
        elif s.startswith("TRACE: "):
            flush()
            name = s[7:].strip()
            assert name in content.TRACE_DEMOS, "unknown TRACE demo " + name
            out.append('<div class="trace-slot" data-trace="' + html.escape(name) + '"></div>')
        elif s.startswith("TIP: "):
            flush()
            out.append('<div class="callout tip"><span class="callout-label">Tip</span><p>' + inline(s[5:]) + "</p></div>")
        elif s.startswith("- "):
            if para:
                out.append("<p>" + inline(" ".join(para)) + "</p>")
                para = []
            items.append(s[2:])
        elif re.match(r"^\d+\. ", s):
            flush()
            # ordered list block
            ol = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i].strip()):
                ol.append(re.sub(r"^\d+\. ", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join("<li>" + inline(x) + "</li>" for x in ol) + "</ol>")
            continue
        elif s.startswith("|"):
            if para or items:
                p, it = para, items
                para, items = [], []
                if p:
                    out.append("<p>" + inline(" ".join(p)) + "</p>")
                if it:
                    out.append("<ul>" + "".join("<li>" + inline(x) + "</li>" for x in it) + "</ul>")
            rows.append([c.strip() for c in s.strip("|").split("|")])
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)


def _strip_code(src):
    """Remove strings and comments so keywords inside them don't count."""
    src = re.sub(r'"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'', '""', src)
    src = re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', '""', src)
    return re.sub(r"#[^\n]*", "", src)


def recursion_ok(src, fname):
    """The professor's rule: 'Use recursion without loops or comprehensions.
    A recursive helper function is allowed.' Returns (ok, reason).
    Mirrored by recursionCheck() in template.html."""
    code = _strip_code(src)
    if not re.search(r"^def\s+" + re.escape(fname) + r"\s*\(", code, re.M):
        return False, f"{fname} is not defined"
    if re.search(r"\b(for|while)\b", code):
        return False, "uses a loop or comprehension"
    lines = code.split("\n")
    recursive = False
    for i, line in enumerate(lines):
        m = re.match(r"^(\s*)def\s+(\w+)\s*\(", line)
        if not m:
            continue
        indent, name = len(m.group(1)), m.group(2)
        body = []
        for nxt in lines[i + 1:]:
            if nxt.strip() and len(nxt) - len(nxt.lstrip()) <= indent:
                break
            body.append(nxt)
        if re.search(r"\b" + re.escape(name) + r"\s*\(", "\n".join(body)):
            recursive = True
    return (True, "") if recursive else (False, "never calls itself")


def verify(ex):
    if not ex.get("hidden"):
        print("NO HIDDEN TESTS", ex["id"])
        return False
    if any(not t.get("label") for t in ex["hidden"]):
        print("HIDDEN TEST WITHOUT LABEL", ex["id"])
        return False
    every = ex["tests"] + ex["hidden"]
    res = json.loads(run_code(ex["solution"], json.dumps(every)))
    bad = [(t, r) for t, r in zip(every, res["tests"]) if not r["ok"]]
    if res["error"] or bad:
        print("FAIL", ex["id"], res["error"], bad)
        return False
    stub = json.loads(run_code(ex["stub"], json.dumps(every)))
    if stub["error"]:
        print("STUB ERROR", ex["id"], stub["error"])
        return False
    if all(r["ok"] for r in stub["tests"]):
        print("STUB PASSES (tests too weak)", ex["id"])
        return False
    if ex.get("mustRecurse"):
        ok_rec, why = recursion_ok(ex["solution"], ex["mustRecurse"])
        if not ok_rec:
            print("RECURSION RULE BROKEN", ex["id"], why)
            return False
    return True


def export(ex):
    """Page copy of an exercise: hidden inputs are encoded, only labels stay readable."""
    out = {k: v for k, v in ex.items() if k != "hidden"}
    out["hidden_labels"] = [t["label"] for t in ex["hidden"]]
    out["hidden_tests_enc"] = base64.b64encode(json.dumps(ex["hidden"]).encode("utf-8")).decode("ascii")
    out.pop("demo", None)
    out["trace"] = make_trace(ex["solution"], *tracer.demo_for(ex), name=ex["id"])
    return out


def make_trace(code, call, setup=None, name=""):
    """Step-by-step recording for the "Watch it run" player; fails the build if empty or cut off."""
    tr = tracer.record(code, call, setup)
    if not tr["steps"] or tr.get("truncated"):
        sys.exit(f"TRACE PROBLEM {name}: {len(tr['steps'])} steps, truncated={tr.get('truncated', False)}")
    return tr


def main():
    ok = True
    n = 0
    for topic in content.TOPICS:
        for ex in topic["exercises"]:
            ok &= verify(ex)
            n += 1
        for q in topic["quizzes"]:
            assert 0 <= q["answer"] < len(q["options"]), q
    for ex in content.MOCK:
        ok &= verify(ex)
        n += 1
    ids = [e["id"] for t in content.TOPICS for e in t["exercises"]] + [e["id"] for e in content.MOCK]
    if len(ids) != len(set(ids)):
        print("DUPLICATE EXERCISE IDS")
        ok = False
    loop_ex = {e["id"]: e for t in content.TOPICS for e in t["exercises"]}.get("count_digits")
    if not loop_ex or "freeze" not in loop_ex["prompt"]:
        print("WHILE-LOOP EXERCISE MISSING ITS FREEZE WARNING")
        ok = False
    if not ok:
        sys.exit("Verification failed")
    print(f"Verified {n} exercises against visible and hidden tests.")

    data = {
        "topics": [dict(t, notes=md(t["notes"]), exercises=[export(e) for e in t["exercises"]]) for t in content.TOPICS],
        "mock": [export(e) for e in content.MOCK],
        "traces": {k: make_trace(d["code"], d["call"], d.get("setup"), name=k) for k, d in content.TRACE_DEMOS.items()},
    }
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    page = tpl.replace("/*__DATA__*/null", blob).replace("#__RUNNER__", RUNNER_SRC.replace("</", "<\\/"))
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print("Wrote index.html", len(page) // 1024, "KB")

    # Standalone copy for ordinary hosting (Netlify etc.): the artifact viewer adds this
    # skeleton itself, a plain web host does not. Only public/ gets published.
    standalone = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        "<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);"
        "padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font-size:14px;"
        "font-family:system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>\n"
        "</head>\n<body>\n" + page + "\n</body>\n</html>\n"
    )
    (HERE / "public").mkdir(exist_ok=True)
    (HERE / "public" / "index.html").write_text(standalone, encoding="utf-8")
    print("Wrote public/index.html", len(standalone) // 1024, "KB")


if __name__ == "__main__":
    main()
