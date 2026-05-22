# composite_objects.py
from PyQt5.QtWidgets    import QDialog, QWidget
from PyQt5.Qt           import Qt, QIcon, QSize


class QAbstractCompositeObject:
    def __init__(self):
        self._init_userinterface()
        self._init_callbacks()
        self._setup_controls()
        self._setup_tooltips()
        self._setup_layouts()

    def _init_userinterface(self):
        pass

    def _init_callbacks(self):
        pass

    def _setup_controls(self):
        pass

    def _setup_tooltips(self):
        pass

    def _setup_layouts(self):
        pass


class QAbstractCompositeWidget(QAbstractCompositeObject, QWidget):
    def __init__(self, parent):
        QWidget.__init__(self, parent)
        QAbstractCompositeObject.__init__(self)


class QAbstractCompositeDialog(QAbstractCompositeObject, QDialog):
    def __init__(self, parent, title, size=None):
        QDialog.__init__(self, parent)
        QAbstractCompositeObject.__init__(self)
        super().setWindowTitle(title)
        super().setWindowIcon(QIcon("icons/main.ico"))
        if size is not None:
            super().setFixedSize(QSize(*size))
        self._setup_dialog_flags()

    def _setup_dialog_flags(self):
        super().setWindowFlags(super().windowFlags() & ~Qt.WindowContextHelpButtonHint)


class QAbstractCompositePopupDialog(QAbstractCompositeDialog):
    def __init__(self, parent, size=None):
        super().__init__(parent, "", size)

    def _setup_dialog_flags(self):
        super().setWindowFlags(Qt.Popup | Qt.FramelessWindowHint)

    def exec_(self, point=None):
        if point is not None:
            super().move(point)
        return super().exec_()