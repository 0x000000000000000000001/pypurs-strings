# pypurs: raw
def _unsafeCodePointAt0(_fallback):
    def _go(s):
        return ord(s[0])

    return _go


def _codePointAt(_fallback):
    def _g1(just):
        def _g2(nothing):
            def _g3(_unsafe):
                def _g4(index):
                    def _g5(s):
                        if index < 0 or index >= len(s):
                            return nothing
                        return just(ord(s[index]))

                    return _g5

                return _g4

            return _g3

        return _g2

    return _g1


def _countPrefix(_fallback):
    def _g1(_unsafe):
        def _g2(pred):
            def _g3(s):
                count = 0
                for c in s:
                    if not pred(ord(c)):
                        return count
                    count += 1
                return count

            return _g3

        return _g2

    return _g1


def _fromCodePointArray(_singleton):
    def _go(cps):
        return "".join(chr(cp) for cp in cps)

    return _go


def _singleton(_fallback):
    def _go(cp):
        return chr(cp)

    return _go


def _take(_fallback):
    def _g1(n):
        def _g2(s):
            if n <= 0:
                return ""
            return s[:n]

        return _g2

    return _g1


def _toCodePointArray(_fallback):
    def _g1(_unsafe):
        def _g2(s):
            return [ord(c) for c in s]

        return _g2

    return _g1
