# Shared test runner: executed by Brython in the page AND by CPython in build.py
# so the model solutions are checked with exactly the logic students see.
import sys
import json
import builtins


class _Capture:
    def __init__(self):
        self.buf = []

    def write(self, s):
        self.buf.append(str(s))

    def flush(self):
        pass


_real_float = builtins.float


def _float(*args):
    # Brython raises TypeError for float("x"); CPython (and the exam) raise ValueError.
    # Re-raise as ValueError so try/except ValueError behaves as it will on the lab machines.
    try:
        return _real_float(*args)
    except TypeError as e:
        if args and isinstance(args[0], str):
            raise ValueError(str(e))
        raise


def _no_input(*args):
    raise RuntimeError("input() is not available here. Exam questions pass values as arguments instead.")


def _err_text(e, src_name):
    name = type(e).__name__
    msg = str(e)
    line = None
    if isinstance(e, SyntaxError):
        line = e.lineno
        msg = e.msg if hasattr(e, "msg") else msg
    else:
        tb = e.__traceback__
        while tb is not None:
            try:
                if tb.tb_frame.f_code.co_filename == src_name:
                    line = tb.tb_lineno
            except Exception:
                pass
            tb = tb.tb_next
    text = name + (": " + msg if msg else "")
    if line:
        text += "  (line " + str(line) + ")"
    return text


def _same(got, exp):
    # Like assertIs / assertIsNone in the course's unittest files: True, False and None
    # must be returned exactly (1, 0 or "" do not count).
    if exp is None or isinstance(exp, bool) or got is None or isinstance(got, bool):
        return got is exp
    if isinstance(exp, (list, tuple)) and isinstance(got, (list, tuple)):
        # check element by element so (0, 20) does not pass for (False, 20)
        return type(got) is type(exp) and len(got) == len(exp) and all(_same(g, e) for g, e in zip(got, exp))
    if isinstance(got, float) or isinstance(exp, float):
        try:
            return abs(got - exp) < 1e-9
        except Exception:
            return False
    return got == exp


def run_code(src, tests_json):
    out = _Capture()
    old_out, old_err = sys.stdout, sys.stderr
    sys.stdout = out
    sys.stderr = out
    ns = {"__name__": "student", "input": _no_input, "float": _float}
    result = {"error": None, "tests": [], "output": ""}
    src_name = "your_code.py"
    try:
        try:
            code = compile(src, src_name, "exec")
            exec(code, ns)
        except BaseException as e:
            result["error"] = _err_text(e, src_name)
        if result["error"] is None:
            for t in json.loads(tests_json):
                local = dict(ns)
                row = {"ok": False, "detail": ""}
                try:
                    if t.get("setup"):
                        exec(compile(t["setup"], src_name, "exec"), local)
                    if t.get("raises"):
                        try:
                            got = eval(t["code"], local)
                            row["detail"] = "No exception was raised (returned " + repr(got) + ")"
                        except BaseException as e:
                            want = local.get(t["raises"]) or getattr(builtins, t["raises"], None)
                            if want is not None and isinstance(e, want):
                                row["ok"] = True
                            else:
                                row["detail"] = "Raised " + _err_text(e, src_name) + " instead of " + t["raises"]
                    else:
                        got = eval(t["code"], local)
                        exp = eval(t["expect"], local)
                        if _same(got, exp):
                            row["ok"] = True
                        else:
                            row["detail"] = "Got " + repr(got) + ", expected " + repr(exp)
                except BaseException as e:
                    row["detail"] = "Crashed: " + _err_text(e, src_name)
                result["tests"].append(row)
    finally:
        sys.stdout, sys.stderr = old_out, old_err
    result["output"] = "".join(out.buf)
    return json.dumps(result)
