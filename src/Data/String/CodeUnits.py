# pypurs: raw
def _is_bmp(s):
    return s.isascii() or max(s) <= "\uffff"


def _to_units(s):
    if _is_bmp(s):
        return list(s)
    raw = s.encode("utf-16-le", "surrogatepass")
    return [chr(raw[i] | (raw[i + 1] << 8)) for i in range(0, len(raw), 2)]


def _from_units(units):
    # Recombine adjacent UTF-16 surrogate pairs into single Python code points
    out = []
    i = 0
    n = len(units)
    while i < n:
        c = ord(units[i])
        if 0xD800 <= c <= 0xDBFF and i + 1 < n:
            c2 = ord(units[i + 1])
            if 0xDC00 <= c2 <= 0xDFFF:
                out.append(chr(0x10000 + ((c - 0xD800) << 10) + (c2 - 0xDC00)))
                i += 2
                continue
        out.append(units[i])
        i += 1
    return "".join(out)


def _utf16_len(s):
    if s.isascii():
        return len(s)
    return len(s.encode("utf-16-le", "surrogatepass")) >> 1


def fromCharArray(a):
    if not a:
        return ""
    return _from_units(a)


def toCharArray(s):
    return _to_units(s)


def singleton(c):
    return c


def _charAt(just):
    def _g1(nothing):
        def _g2(i):
            def _g3(s):
                if _is_bmp(s):
                    return just(s[i]) if 0 <= i < len(s) else nothing
                units = _to_units(s)
                return just(units[i]) if 0 <= i < len(units) else nothing

            return _g3

        return _g2

    return _g1


def _toChar(just):
    def _g1(nothing):
        def _g2(s):
            if _utf16_len(s) == 1:
                return just(s)
            return nothing

        return _g2

    return _g1


def length(s):
    return _utf16_len(s)


def countPrefix(p):
    def _go(s):
        units = s if s.isascii() or _is_bmp(s) else _to_units(s)
        i = 0
        n = len(units)
        while i < n and p(units[i]):
            i += 1
        return i

    return _go


def _find_units(hay, needle, start, rev=False):
    h_len = len(hay)
    n_len = len(needle)
    if n_len == 0:
        if rev:
            return min(max(start, 0), h_len)
        return start if 0 <= start <= h_len else -1
    if rev:
        hi = min(start, h_len - n_len)
        for i in range(hi, -1, -1):
            if hay[i : i + n_len] == needle:
                return i
        return -1
    lo = max(start, 0)
    for i in range(lo, h_len - n_len + 1):
        if hay[i : i + n_len] == needle:
            return i
    return -1


def _indexOf(just):
    def _g1(nothing):
        def _g2(x):
            def _g3(s):
                if _is_bmp(s) and _is_bmp(x):
                    idx = s.find(x)
                    return nothing if idx == -1 else just(idx)
                idx = _find_units(_to_units(s), _to_units(x), 0)
                return nothing if idx == -1 else just(idx)

            return _g3

        return _g2

    return _g1


def _indexOfStartingAt(just):
    def _g1(nothing):
        def _g2(x):
            def _g3(startAt):
                def _g4(s):
                    if _is_bmp(s) and _is_bmp(x):
                        if startAt < 0 or startAt > len(s):
                            return nothing
                        idx = s.find(x, startAt)
                        return nothing if idx == -1 else just(idx)
                    hu = _to_units(s)
                    if startAt < 0 or startAt > len(hu):
                        return nothing
                    idx = _find_units(hu, _to_units(x), startAt)
                    return nothing if idx == -1 else just(idx)

                return _g4

            return _g3

        return _g2

    return _g1


def _lastIndexOf(just):
    def _g1(nothing):
        def _g2(x):
            def _g3(s):
                if _is_bmp(s) and _is_bmp(x):
                    idx = s.rfind(x)
                    return nothing if idx == -1 else just(idx)
                hu = _to_units(s)
                idx = _find_units(hu, _to_units(x), len(hu), rev=True)
                return nothing if idx == -1 else just(idx)

            return _g3

        return _g2

    return _g1


def _lastIndexOfStartingAt(just):
    def _g1(nothing):
        def _g2(x):
            def _g3(startAt):
                def _g4(s):
                    if _is_bmp(s) and _is_bmp(x):
                        if startAt < 0:
                            idx = s.rfind(x, 0, len(x)) if x else 0
                            return just(0) if (idx == 0) else nothing
                        end = min(len(s), startAt + len(x))
                        idx = s.rfind(x, 0, end)
                        return nothing if idx == -1 else just(idx)
                    hu = _to_units(s)
                    idx = _find_units(hu, _to_units(x), max(startAt, 0), rev=True)
                    return nothing if idx == -1 else just(idx)

                return _g4

            return _g3

        return _g2

    return _g1


def take(n):
    def _go(s):
        if n <= 0:
            return ""
        if _is_bmp(s):
            return s[:n]
        return _from_units(_to_units(s)[:n])

    return _go


def drop(n):
    def _go(s):
        if n <= 0:
            return s
        if _is_bmp(s):
            return s[n:]
        return _from_units(_to_units(s)[n:])

    return _go


def slice(b):
    def _g1(e):
        def _g2(s):
            if _is_bmp(s):
                return s[b:e]
            return _from_units(_to_units(s)[b:e])

        return _g2

    return _g1


def splitAt(i):
    def _go(s):
        idx = max(0, i)
        if _is_bmp(s):
            return {"before": s[:idx], "after": s[idx:]}
        units = _to_units(s)
        return {"before": _from_units(units[:idx]), "after": _from_units(units[idx:])}

    return _go
