# push_button_ex.py
from PyQt5.Qt                       import Qt, QColor, QPainter, QIcon, QStyleOptionButton, QStyle, QRect
from PyQt5.QtWidgets                import QPushButton
from classes.qt.smooth_animation    import QSmoothAnimation
from enum                           import IntEnum


class QPushButtonExMode(IntEnum):
    PUSH                = 0
    CHECKED             = 1
    TRISTATE            = 2


class QPushButtonEx(QPushButton):
    _ARROW_ICON_WIDTH   = 8

    """ Класс с 3-мя состояниями кнопки и кастомным isChecked и setChecked для структур """
    def __init__(self, text = None, mode: QPushButtonExMode = QPushButtonExMode.PUSH):
        super().__init__(text or "")
        self.setMouseTracking(True)
        self.clicked.connect(self._on_clicked)
        self._mode              = mode
        self._state             = Qt.Unchecked
        self._toolbox_callback  = None
        self._toolbox_hovered   = False
        self._checked_color     = QColor(  0, 102, 204, 120)  # Голубой
        self._partially_color   = QColor(192, 192, 192, 120)  # Серый
        self._unchecked_color   = QColor(255, 255, 255,   0)  # Без фона
        self._animation         = QSmoothAnimation(self)

    def mousePressEvent(self, event):
        if self._toolbox_callback and event.pos().x() >= self.rect().right()-self._ARROW_ICON_WIDTH-3:
            # Нажатие по toolbox-кнопке
            self._toolbox_callback()
            self._animation.start(forward=False)
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._toolbox_callback:
            flag = event.pos().x() >= self.rect().right()-self._ARROW_ICON_WIDTH-3
            if flag != self._toolbox_hovered:
                # Курсор покинул/переместился на toolbox-кнопку
                self._toolbox_hovered = flag
                self.repaint()
        super().mouseMoveEvent(event)

    def enterEvent(self, event):
        self._animation.start(forward=True)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._animation.start(forward=False)
        self._toolbox_hovered = False
        super().leaveEvent(event)

    def _on_clicked(self):
        match self._mode:
            case QPushButtonExMode.CHECKED:
                self._state = Qt.Unchecked    if self._state == Qt.Checked else Qt.Checked
            case QPushButtonExMode.TRISTATE:
                self._state = self._state + 1 if self._state  < Qt.Checked else Qt.Unchecked
            case _:
                pass
        self.update()

    def isChecked(self) -> bool | None:
        return None if self._state == Qt.PartiallyChecked else (self._state == Qt.Checked)

    def setChecked(self, state: bool | None):
        self._state = Qt.PartiallyChecked if state is None else (Qt.Checked if state else Qt.Unchecked)
        self.update()

    def a_setColors(self, unchecked: QColor = None, partially: QColor = None, checked: QColor = None):
        """ Установка цвета для разных состояний кнопки """
        self._checked_color   = self._checked_color   if checked   is None else checked
        self._partially_color = self._partially_color if partially is None else partially
        self._unchecked_color = self._unchecked_color if unchecked is None else unchecked

    def a_setToolbox(self, callback):
        self._toolbox_callback = callback

    def a_hasToolbox(self):
        return self._toolbox_callback is not None

    def paintEvent(self, event):
        option   = QStyleOptionButton()
        painter  = QPainter(self)
        rect     = self.rect()
        rect_obj = rect.adjusted(0, 0, -self._ARROW_ICON_WIDTH, 0) if self._toolbox_callback else rect
        opacity  = self._animation.get_value()
        # Выбор цвета фона в зависимости от состояния
        match self._state:
            case Qt.Checked:
                color = self._checked_color
            case Qt.PartiallyChecked:
                color = self._partially_color
            case _:
                color = self._unchecked_color
        # Рисуем кнопку по умолчанию + плавное наложение фокуса, если мышка над кнопкой
        option.initFrom(self)
        option.state &= ~QStyle.State_MouseOver
        self.style().drawPrimitive(QStyle.PE_PanelButtonBevel, option, painter, self)
        if opacity > 0.0:
            painter.setOpacity(opacity)
            option.state |= QStyle.State_MouseOver
            self.style().drawPrimitive(QStyle.PE_PanelButtonBevel, option, painter, self)
            painter.setOpacity(1.0)
        # Дорисовываем поверх цвет фона
        painter.setBrush(color)
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(rect.adjusted(2, 2, -2, -2), 3, 3)
        # Дорисовываем поверх иконку
        icon = self.icon()
        if not icon.isNull():
            state = self._state == Qt.Checked
            icon.paint(painter, rect_obj, Qt.AlignCenter | Qt.AlignVCenter, QIcon.Normal, state)
        # Дорисовываем поверх текст
        text = self.text()
        if text:
            painter.setFont(self.font())
            painter.setPen(QColor(0, 0, 0))
            painter.drawText(rect_obj, Qt.AlignCenter | Qt.AlignVCenter, text)
        # При наличии toolbox кнопки
        if self._toolbox_callback:
            icon = QIcon("icons/down_arrow.png")
            rect = QRect(rect.right() - self._ARROW_ICON_WIDTH - 2, rect.top(), self._ARROW_ICON_WIDTH, rect.height())
            if option.state & QStyle.State_MouseOver:
                # toolbox кнопка в фокусе
                painter.setOpacity(opacity)
                painter.setBrush(QColor(0, 102, 255, (128 if self._toolbox_hovered else 64)))
                painter.drawRoundedRect(rect.adjusted(-2, 2, 1, -2), 3, 3)
                painter.setOpacity(1.0)
            icon.paint(painter, rect, Qt.AlignVCenter, QIcon.Normal, False)