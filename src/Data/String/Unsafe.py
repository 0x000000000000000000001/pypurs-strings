# pypurs: raw
def _is_bmp(s):
    return not s or max(s) <= "\uffff"


def _to_units(s):
    if _is_bmp(s):
        return s
    raw = s.encode("utf-16-le", "surrogatepass")
    return [chr(raw[i] | (raw[i + 1] << 8)) for i in range(0, len(raw), 2)]


def charAt(i):
    def _go(s):
        units = _to_units(s)
        if 0 <= i < len(units):
            return units[i]
        raise RuntimeError("Data.String.Unsafe.charAt: Invalid index.")

    return _go


def char(s):
    units = _to_units(s)
    if len(units) == 1:
        return units[0]
    raise RuntimeError("Data.String.Unsafe.char: Expected string of length 1.")
