# spin_box_ex.py
from PyQt5.Qt           import Qt, QDoubleValidator, QTimer, QEvent
from PyQt5.QtCore       import pyqtSignal
from PyQt5.QtWidgets    import QAbstractSpinBox


class QSpinBoxEx(QAbstractSpinBox):
    """
    SpinBox с тремя состояниями и специфичным форматом изменяемого значения: float | None
    Изменение значений осуществляется следующим образом: value -> special_text -> special_value -> value
    """
    valueChanged = pyqtSignal(object, object) # value: float | None, is_step_up: bool | None

    def __init__(self, parent=None, step=0.1, suffix="", special_text="[Без изменений]", special_value=0.0):
        super().__init__(parent)
        self._special_text  = special_text
        self._special_value = special_value
        self._suffix        = suffix
        self._truncated     = False
        self._value         = None
        self._step          = step
        self._decimals      = 2
        self._minimum       = 0.0
        self._maximum       = 99.9

        self._validator     = QDoubleValidator(self._minimum, self._maximum, self._decimals)
        self._validator.setNotation(QDoubleValidator.StandardNotation)
        self._validator.setLocale(self.locale())

        self.lineEdit().installEventFilter(self)
        self.update()

    def _remove_suffix(self, text):
        if self._suffix and text.endswith(self._suffix):
            text = text[:-len(self._suffix)]
        return text

    def eventFilter(self, obj, event):
        if obj == self.lineEdit() and event.type() == QEvent.MouseButtonPress:
            # Выделяем всю строку при нажатии на текстовое поле
            QTimer.singleShot(0, self.lineEdit().selectAll)
        return super().eventFilter(obj, event)

    def focusOutEvent(self, event):
        text = self.lineEdit().text().strip().removesuffix(self._suffix)
        state, _, _ = self.validate(text, 0)
        if state == QDoubleValidator.Acceptable or not text:
            self.interpretText()
            self.update()
        super().focusOutEvent(event)

    def validate(self, text: str, pos: int):
        if not text or text == self._special_text:
            return QDoubleValidator.Acceptable, text, pos
        if len(text) >= 2 and text.startswith('0') and text[1] not in (',', '.'):
            return QDoubleValidator.Invalid, text, pos

        text = self._remove_suffix(text).replace('.', ',')
        state, text, pos = self._validator.validate(text, pos)
        return state, text + self._suffix, pos

    def interpretText(self):
        text = self.lineEdit().text().strip()
        if not text or text == self._special_text:
            self._value = None
            self.valueChanged.emit(self._value, None)
            return

        text = self._remove_suffix(text).replace(',', '.')
        self._value = min(max(float(text), self._minimum), self._maximum)
        self.valueChanged.emit(self._value, None)

    def update(self):
        if self._value is None:
            text = self._special_text
        else:
            text = f"{self._value:.{self._decimals}f}"
            if self._truncated:
                text = text.rstrip('0').rstrip('.')
            text = text.replace('.', ',') + self._suffix

        self.lineEdit().setText(text)
        super().update()

    def value(self) -> float | None:
        return None if self._value is None else round(self._value, self._decimals)

    def setValue(self, value: float | None):
        self._value = value
        self.update()

    def setDecimals(self, decimals, truncated=False):
        """ Устанавливает количество знаков после запятой и флаг обрезки лишних нулей после запятой """
        self._decimals      = decimals
        self._truncated     = truncated
        self._validator     = QDoubleValidator(self._minimum, self._maximum, self._decimals)
        self.update()

    def setRange(self, _min, _max):
        self._maximum       = max(_min, _max)
        self._minimum       = min(_min, _max)
        if self._value is not None:
            self._value     = min(max(self._value, self._minimum), self._maximum)
        self._special_value = min(max(self._special_value, self._minimum), self._maximum)
        self._validator     = QDoubleValidator(self._minimum, self._maximum, self._decimals)
        self.update()

    def setSpecialValueText(self, text):
        self._special_text  = text
        if self._value is None:
            self.lineEdit().setText(text)

    def setSuffix(self, suffix):
        self._suffix        = suffix
        self.update()

    def suffix(self) -> str:
        return self._suffix

    def singleStep(self) -> float:
        return self._step

    def setSingleStep(self, value: float):
        self._step = value

    def stepEnabled(self):
        return QAbstractSpinBox.StepUpEnabled | QAbstractSpinBox.StepDownEnabled

    def stepBy(self, count: int):
        if count == 0:
            return
        self.interpretText() # На случай, если пользователь ввел новое значение
        if self._value is None:
            if (count > 0 and self._special_value == self._maximum) or \
               (count < 0 and self._special_value == self._minimum):
                return
            # Задерживаемся на special_value, которое должно было идти до того, как вывели special_text
            self._value = self._special_value
            self.stepBy(count - 1 if count > 0 else count + 1)
        else:
            delta = self._step * count
            value = round(self._value, self._decimals)
            # При достижении special_value выводится сначала special_text, а затем только само special_value
            # Упрощать не буду, так как тяжело воспринимается и без этого
            if delta > 0:
                if value >= self._special_value:
                    if value + delta > self._maximum:
                        value = self._maximum
                    else:
                        value += delta
                else:
                    if value + delta < self._special_value:
                        value += delta
                    else:
                        value = None
            else:
                if value <= self._special_value:
                    if value + delta < self._minimum:
                        value = self._minimum
                    else:
                        value += delta
                else:
                    if value + delta > self._special_value:
                        value += delta
                    else:
                        value = None
            self._value = value
        self.update()
        self.lineEdit().selectAll()
        self.valueChanged.emit(self._value, count > 0)