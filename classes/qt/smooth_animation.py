# smooth_animation.py
from PyQt5.QtCore       import QPropertyAnimation, QEasingCurve, pyqtProperty, QObject
from PyQt5.QtWidgets    import QWidget

""" # Пример использования:
class QSomeWidget:
    def __init__(self, ...):
        ...
        self._animation = QFrameAnimation(self)

    def enterEvent(self, event):
        self._animation.start(forward=True)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._animation.start(forward=False)
        super().leaveEvent(event)
        
    def paintEvent(self, event):
        animation_value = self._animation.get_value()
        ... # Рисуем что-то в зависимости от значения в animation_value
"""


class QSmoothAnimation(QObject):
    """ Класс, обеспечивающий плавное затухание/усиление анимации """
    def __init__(self, parent: QWidget, duration=250, curve=QEasingCurve.Linear):
        super().__init__()
        self._current_value      = 0.0
        self._repaint_callback   = parent.repaint
        self._property_animation = QPropertyAnimation(self, b"_property", self)
        self._property_animation.setEasingCurve(curve)
        self._property_animation.setDuration(duration)

    def set_value(self, value: float):
        self._current_value = value
        self._repaint_callback()

    def get_value(self) -> float:
        return self._current_value

    _property = pyqtProperty(float, get_value, set_value)

    def start(self, forward: bool):
        self._property_animation.stop()
        if forward:
            self._property_animation.setDirection(QPropertyAnimation.Forward)
            self._property_animation.setStartValue(self._current_value)
            self._property_animation.setEndValue(1.0)
        else:
            self._property_animation.setDirection(QPropertyAnimation.Backward)
            self._property_animation.setEndValue(self._current_value)
            self._property_animation.setStartValue(0.0)
        self._property_animation.start()