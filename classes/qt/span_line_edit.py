# span_line_edit.py
from PyQt5.QtGui        import QRegExpValidator
from PyQt5.QtWidgets    import QLineEdit
from PyQt5.QtCore       import QRegExp
from typing             import List


class QSpanLineEdit(QLineEdit):
    """ Класс текстового поля с возможностью ввода диапазона чисел, как при печати в Word """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setValidator(QRegExpValidator(QRegExp(r"^((\d+\-\d+|\d+\+|\d+)( *, *|$))+")))

    def a_getSpans(self) -> List[List[int]]:
        """ Преобразует введенные значения в список """
        spans = []
        text  = self.text() # Пример содержимого строки: "1, 5, 9-11, 15+"
        regex = QRegExp(r"\d+\-\d+|\d+\+|\d+")
        pos   = regex.indexIn(text, 0)
        while pos != -1:
            token = regex.cap(0)
            if token.isdigit():
                start = end = int(token)
            elif '+' in token:
                start, end  = int(token[:-1]), None
            elif '-' in token:
                vals        = token.split('-')
                start, end  = int(vals[0]), int(vals[1])
                if start > end:
                    start, end = end, start
            else: # По идее это недосягаемая строчка
                raise ValueError(f"{token} is not a supported value!")
            spans.append((start, end))
            pos = regex.indexIn(text, pos + regex.matchedLength())
        return spans # Пример возвращаемого значения: [(1, 1), (5, 5), (9, 11), (15, None)]
