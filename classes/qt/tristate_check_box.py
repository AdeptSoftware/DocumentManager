# tristate_check_box.py
from PyQt5.QtWidgets    import QCheckBox
from PyQt5.Qt           import Qt


class QTriCheckBox(QCheckBox):
    """ Checkbox с тремя состояниями и специфичным форматом состояния: bool | None """
    def __init__(self, text):
        super().__init__(text)
        self.setTristate(True)

    def setChecked(self, flag: bool | None):
        super().setCheckState(Qt.PartiallyChecked if flag is None else (Qt.Checked if flag else Qt.Unchecked))

    def isChecked(self) -> bool | None:
        state = super().checkState()
        return None if state == Qt.PartiallyChecked else (state == Qt.Checked)