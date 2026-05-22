# regular_expression.py
from typing import List, Tuple
import re


class RegExp:
    def __init__(self, pattern: str, ignore_case: bool):
        self._regex   = re.compile(pattern, re.IGNORECASE if ignore_case else re.NOFLAG)
        self._groups  = []                                                                                              # type: List[Tuple[str, int, int]]
        self._nesting = False

    def search(self, string: str):
        self._groups  = []
        self._nesting = False
        for result in self._regex.finditer(string):
            last      = -1
            groups    = [(result.group(0), result.start(0), result.end(0))]
            for index, group in enumerate(result.groups(), start=1):
                self._nesting = True
                first = result.start(index)
                if first > last: # Оставим группы только для первого уровня вложенности
                    last = result.end(index)
                    groups.append((group, first, last))

            if len(groups) > 1:
                groups.pop(0)
            self._groups += groups
        return len(self._groups) > 0

    def has_nesting(self):
        return self._nesting

    def groups(self):
        for group in self._groups:
            yield group