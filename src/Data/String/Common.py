# pypurs: raw
def _localeCompare(lt):
    def _g1(eq):
        def _g2(gt):
            def _g3(s1):
                def _g4(s2):
                    if s1 < s2:
                        return lt
                    if s1 > s2:
                        return gt
                    return eq

                return _g4

            return _g3

        return _g2

    return _g1


def replace(s1):
    def _g1(s2):
        def _g2(s3):
            return s3.replace(s1, s2, 1)

        return _g2

    return _g1


def replaceAll(s1):
    def _g1(s2):
        def _g2(s3):
            return s3.replace(s1, s2)

        return _g2

    return _g1


def split(sep):
    def _go(s):
        if sep == "":
            return list(s)
        return s.split(sep)

    return _go


def toLower(s):
    return s.lower()


def toUpper(s):
    return s.upper()


def trim(s):
    return s.strip()


def joinWith(s):
    def _go(xs):
        return s.join(xs)

    return _go
