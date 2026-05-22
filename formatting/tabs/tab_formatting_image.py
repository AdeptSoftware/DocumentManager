# tab_formatting_image.py
from PyQt5.QtWidgets                        import QGroupBox, QLabel, QVBoxLayout, QHBoxLayout, QCheckBox
from PyQt5.Qt                               import Qt
from formatting.structures                  import FormattingImage, FormattingWarning, ParagraphFormat
from formatting.dialogs.dialog_text_format  import ParagraphFormatDialog
from classes.qt.tristate_check_box          import QTriCheckBox
from classes.qt.spin_box_ex                 import QSpinBoxEx
from classes.qt.push_button_ex              import QPushButtonEx
from classes.qt.composite_objects           import QAbstractCompositeWidget
from formatting.utils                       import *


class FormattingImageTab(QAbstractCompositeWidget):
    def __init__(self, parent, data: FormattingImage):
        assert data is not None
        self._data                  = data
        self._data.paragraph_format = init_struct(ParagraphFormat, self._data.paragraph_format)
        super().__init__(parent)

    def _init_userinterface(self):
        # Размеры изображений
        self._box_size              = QGroupBox("Размеры")
        self._chk_autofit           = QTriCheckBox("Автоподбор")
        self._lbl_width             = QLabel("Ширина:")
        self._spn_width             = QSpinBoxEx(suffix=" см")
        self._lbl_height            = QLabel("Высота:")
        self._spn_height            = QSpinBoxEx(suffix=" см")
        # Дополнительные настройки
        self._lbl_options           = QLabel("Дополнительные настройки")
        self._btn_paragraph         = QPushButtonEx("Абзац")
        self._chk_remove            = QCheckBox("Удалить все изображения")

    def _setup_layouts(self):
        layout1 = QHBoxLayout()
        layout1.addWidget(self._chk_autofit)
        layout1.addWidget(self._lbl_width,  alignment=Qt.AlignRight)
        layout1.addWidget(self._spn_width)
        layout1.addWidget(self._lbl_height, alignment=Qt.AlignRight)
        layout1.addWidget(self._spn_height)
        self._box_size.setLayout(layout1)
        layout1.setContentsMargins(10, 0, 5, 5)
        layout1.setSpacing(5)

        layout2 = QHBoxLayout()
        layout2.addWidget(self._lbl_options)
        layout2.setContentsMargins(10, 0, 0, 0)

        layout3 = QHBoxLayout()
        layout3.addWidget(self._chk_remove)
        layout3.setContentsMargins(10, 0, 0, 0)

        layout = QVBoxLayout()
        layout.addWidget(self._box_size)
        layout.addLayout(layout2)
        layout.addWidget(self._btn_paragraph)
        layout.addLayout(layout3)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)
        layout.addStretch()
        self.setLayout(layout)

    def _init_callbacks(self):
        self._chk_autofit.clicked.connect(self._on_checkbox_autofit)
        self._btn_paragraph.clicked.connect(self._on_button_paragraph)

    def _setup_controls(self):
        self._chk_remove.setChecked(self._data.remove_all)
        self._chk_autofit.setChecked(self._data.autofit)
        self._spn_height.setValue(self._data.height)
        self._spn_width.setValue(self._data.width)
        self._on_checkbox_autofit()

        self._spn_height.setFixedWidth(125)
        self._spn_width.setFixedWidth(125)

        update_checkable_button(self._btn_paragraph, ParagraphFormat, self._data.paragraph_format)

    def _on_checkbox_autofit(self):
        self._spn_width.setDisabled(self._chk_autofit.checkState() != Qt.Unchecked)
        self._spn_height.setDisabled(self._chk_autofit.checkState() != Qt.Unchecked)

    def _on_button_paragraph(self):
        dialog = ParagraphFormatDialog(self, self._data.paragraph_format)
        if dialog.exec_():
            update_checkable_button(self._btn_paragraph, ParagraphFormat, self._data.paragraph_format)

    def a_checkData(self) -> FormattingWarning:
        self._update()

        other                   = FormattingImage()
        other.paragraph_format  = ParagraphFormat()
        if self._data.compare(other):
            return FormattingWarning.NO_FORMAT
        return FormattingWarning.NONE

    def _update(self):
        self._data.remove_all   = self._chk_remove.isChecked()
        self._data.autofit      = self._chk_autofit.isChecked()
        self._data.height       = self._spn_height.value()
        self._data.width        = self._spn_width.value()

        if self._data.autofit is not None and not self._data.autofit and self._data.width is None:
            self._data.autofit  = None
        if self._data.autofit is None or self._data.autofit:
            self._data.width    = None
            self._data.height   = None
