"""Record a step-by-step trace of a model solution with CPython (build time only).

The page replays these traces in the "Watch it run" player. Brython's sys.settrace
drops function-level line events once frame.f_locals is read, so live tracing in
the browser isn't reliable; recording here also matches the lab machines exactly.

Value encoding (kept small because every step stores the whole call stack):
  scalar / other   -> its repr string
  list             -> {"l": [...], "id": n}
  tuple            -> {"t": [...]}
  dict             -> {"d": [[key_repr, value], ...], "id": n}
  object           -> {"o": class_name, "a": [[attr, value], ...], "id": n}
"""
import io
import sys
import types

SOURCE = "solution.py"
MAX_STEPS = 400
MAX_ITEMS = 30
MAX_DEPTH = 4


class _Enc:
    def __init__(self):
        self.ids = {}
        self.keep = []          # keep objects alive so id() values are never reused

    def oid(self, o):
        k = id(o)
        if k not in self.ids:
            self.ids[k] = len(self.ids) + 1
            self.keep.append(o)
        return self.ids[k]

    def enc(self, v, depth=0):
        if v is None or isinstance(v, (bool, int, float, str)):
            return repr(v)
        if depth >= MAX_DEPTH:
            return "…"
        if isinstance(v, list):
            return {"l": [self.enc(x, depth + 1) for x in v[:MAX_ITEMS]], "id": self.oid(v), **({"more": len(v)} if len(v) > MAX_ITEMS else {})}
        if isinstance(v, tuple):
            return {"t": [self.enc(x, depth + 1) for x in v[:MAX_ITEMS]]}
        if isinstance(v, dict):
            items = list(v.items())[:MAX_ITEMS]
            return {"d": [[repr(k), self.enc(x, depth + 1)] for k, x in items], "id": self.oid(v)}
        if hasattr(v, "__dict__") and not isinstance(v, (types.FunctionType, type, types.ModuleType)):
            attrs = [[k, self.enc(x, depth + 1)] for k, x in vars(v).items() if not k.startswith("__")]
            return {"o": type(v).__name__, "a": attrs, "id": self.oid(v)}
        r = repr(v)
        return r if len(r) <= 80 else r[:77] + "..."


def _shown(name, value):
    if name.startswith("__"):
        return False
    return not isinstance(value, (types.FunctionType, types.BuiltinFunctionType, type, types.ModuleType))


def record(solution, call, setup=None):
    """Run `setup` then evaluate `call` against `solution`, recording every line
    executed inside the solution's functions. Returns a JSON-able dict."""
    enc = _Enc()
    steps = []
    out = io.StringIO()
    ns = {"__name__": "demo"}
    exec(compile(solution, SOURCE, "exec"), ns)
    truncated = False

    def stack_of(frame):
        frames = []
        f = frame
        while f is not None:
            if f.f_code.co_filename == SOURCE and f.f_code.co_name != "<module>":
                frames.append(f)
            f = f.f_back
        frames.reverse()
        # [function name, [[name, value], ...], number of parameters (they come first in f_locals)]
        return [[f.f_code.co_name, [[k, enc.enc(v)] for k, v in f.f_locals.items() if _shown(k, v)], f.f_code.co_argcount] for f in frames]

    class _Stop(Exception):
        pass

    def tracer(frame, event, arg):
        nonlocal truncated
        if frame.f_code.co_filename != SOURCE or frame.f_code.co_name == "<module>":
            return None
        if event == "call":
            return tracer
        if len(steps) >= MAX_STEPS:
            truncated = True
            raise _Stop()
        step = {"l": frame.f_lineno, "e": event[0], "s": stack_of(frame), "o": len(out.getvalue())}
        if event == "return":
            step["v"] = enc.enc(arg)
        elif event == "exception":
            step["x"] = arg[0].__name__ + (": " + str(arg[1]) if str(arg[1]) else "")
        steps.append(step)
        return tracer

    result, error = None, None
    old_out = sys.stdout
    sys.stdout = out
    sys.settrace(tracer)
    try:
        if setup:
            exec(compile(setup, "<demo>", "exec"), ns)
        result = enc.enc(eval(compile(call, "<demo>", "eval"), ns))
    except _Stop:
        pass
    except Exception as e:
        error = type(e).__name__ + (": " + str(e) if str(e) else "")
    finally:
        sys.settrace(None)
        sys.stdout = old_out
    trace = {"code": solution, "call": call, "steps": steps, "out": out.getvalue()}
    if setup:
        trace["setup"] = setup
    if error:
        trace["error"] = error
    else:
        trace["result"] = result
    if truncated:
        trace["truncated"] = True
    return trace


def demo_for(ex):
    """The call to replay: an explicit ex["demo"], else the first visible test that
    calls the solution (setup kept, so class exercises build their objects)."""
    if ex.get("demo"):
        d = ex["demo"]
        return d["call"], d.get("setup")
    t = ex["tests"][0]
    return t["code"], t.get("setup")
