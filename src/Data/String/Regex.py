# pypurs: raw
import re


def _translate_js_regex(src: str) -> str:
    # Translate JS named capture groups (?<name>...) -> (?P<name>...) and \k<name> -> (?P=name)
    out = re.sub(r"\(\?<(?![=!])([A-Za-z_]\w*)>", r"(?P<\1>", src)
    out = re.sub(r"\\k<([A-Za-z_]\w*)>", r"(?P=\1)", out)
    return out


class _JsRegex:
    __slots__ = (
        "source",
        "flags_str",
        "pattern",
        "global_flag",
        "ignore_case",
        "multiline",
        "dot_all",
        "sticky",
        "unicode",
    )

    def __init__(self, source: str, flags_str: str):
        self.source = source
        self.flags_str = "".join(sorted(set(flags_str)))
        self.global_flag = "g" in flags_str
        self.ignore_case = "i" in flags_str
        self.multiline = "m" in flags_str
        self.dot_all = "s" in flags_str
        self.sticky = "y" in flags_str
        self.unicode = "u" in flags_str
        re_flags = 0
        if self.ignore_case:
            re_flags |= re.IGNORECASE
        if self.multiline:
            re_flags |= re.MULTILINE
        if self.dot_all:
            re_flags |= re.DOTALL
        self.pattern = re.compile(_translate_js_regex(source), re_flags)


def showRegexImpl(r):
    src = r.source if r.source else "(?:)"
    return f"/{src}/{r.flags_str}"


def regexImpl(left):
    def _g1(right):
        def _g2(s1):
            def _g3(s2):
                try:
                    return right(_JsRegex(s1, s2))
                except re.error as exc:
                    return left(str(exc))

            return _g3

        return _g2

    return _g1


def source(r):
    return r.source


def flagsImpl(r):
    return {
        "multiline": r.multiline,
        "ignoreCase": r.ignore_case,
        "global": r.global_flag,
        "dotAll": r.dot_all,
        "sticky": r.sticky,
        "unicode": r.unicode,
    }


def test(r):
    def _go(s):
        if r.sticky:
            return r.pattern.match(s) is not None
        return r.pattern.search(s) is not None

    return _go


def _match(just):
    def _g1(nothing):
        def _g2(r):
            def _g3(s):
                if r.global_flag:
                    ms = [just(m.group(0)) for m in r.pattern.finditer(s)]
                    return just(ms) if ms else nothing
                m = r.pattern.match(s) if r.sticky else r.pattern.search(s)
                if m is None:
                    return nothing
                out = [just(m.group(0))]
                for g in m.groups():
                    out.append(nothing if g is None else just(g))
                return just(out)

            return _g3

        return _g2

    return _g1


def _expand_js_replacement(repl: str, m: re.Match[str], s: str) -> str:
    out = []
    i = 0
    n = len(repl)
    while i < n:
        if repl[i] == "$" and i + 1 < n:
            nxt = repl[i + 1]
            if nxt == "$":
                out.append("$")
                i += 2
                continue
            if nxt == "&":
                out.append(m.group(0))
                i += 2
                continue
            if nxt == "`":
                out.append(s[: m.start()])
                i += 2
                continue
            if nxt == "'":
                out.append(s[m.end() :])
                i += 2
                continue
            if nxt.isdigit():
                num_s = nxt
                step = 2
                if i + 2 < n and repl[i + 2].isdigit():
                    cand = int(repl[i + 1 : i + 3])
                    if 1 <= cand <= len(m.groups()):
                        num_s = repl[i + 1 : i + 3]
                        step = 3
                idx = int(num_s)
                if 1 <= idx <= len(m.groups()):
                    val = m.group(idx)
                    out.append("" if val is None else val)
                    i += step
                    continue
        out.append(repl[i])
        i += 1
    return "".join(out)


def replace(r):
    def _g1(s1):
        def _g2(s2):
            count = 0 if r.global_flag else 1
            return r.pattern.sub(lambda m: _expand_js_replacement(s1, m, s2), s2, count=count)

        return _g2

    return _g1


def _replaceBy(just):
    def _g1(nothing):
        def _g2(r):
            def _g3(f):
                def _g4(s):
                    count = 0 if r.global_flag else 1

                    def _cb(m):
                        groups = [nothing if g is None else just(g) for g in m.groups()]
                        return f(m.group(0))(groups)

                    return r.pattern.sub(_cb, s, count=count)

                return _g4

            return _g3

        return _g2

    return _g1


def _search(just):
    def _g1(nothing):
        def _g2(r):
            def _g3(s):
                m = r.pattern.search(s)
                return nothing if m is None else just(m.start())

            return _g3

        return _g2

    return _g1


def split(r):
    def _go(s):
        if s == "":
            return [] if r.pattern.search("") is not None else [""]
        out = []
        last = 0
        pos = 0
        n = len(s)
        while pos <= n:
            m = r.pattern.search(s, pos)
            if m is None:
                break
            start, end = m.span()
            if end == start:
                if start == n:
                    break
                if end == last:
                    pos = start + 1
                    continue
            out.append(s[last:start])
            for g in m.groups():
                out.append(g)
            last = end
            pos = end if end > start else end + 1
        out.append(s[last:])
        return out

    return _go
