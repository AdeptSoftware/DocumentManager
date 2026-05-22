# dialog_base_style.py
from PyQt5.QtWidgets                            import QGridLayout, QGroupBox, QPushButton, QMessageBox, QLabel
from classes.qt.composite_objects               import QAbstractCompositeDialog
from classes.qt.push_button_ex                  import QPushButtonEx
from classes.qt.preset_combo_box                import QPresetComboBox
from word.structures import *
from formatting.utils                           import init_struct
from formatting.dialogs.dialog_text_format      import ParagraphFormatDialog
from formatting.dialogs.popup_text_font         import PopupTextFontDialog
from formatting.dialogs.dialog_table_borders    import TableBordersAndShadingDialog
from formatting.dialogs.dialog_table_parameters import TableParametersDialog
from formatting.dialogs.dialog_table_properties import TablePropertiesDialog
from pathlib                                    import Path
from json                                       import loads, dumps


class FormattingBaseStyleDialog(QAbstractCompositeDialog):
    def __init__(self, parent, filename: str):
        self._file                      = Path(filename)
        self._data                      = WordStyleFile(loads(self._file.read_text()) if self._file.exists() else {})
        self._data.paragraph_format     = init_struct(ParagraphFormat,  self._data.paragraph_format)
        self._data.text_font            = init_struct(TextFont,         self._data.text_font)
        self._data.table_parameters     = init_struct(TableParameters,  self._data.table_parameters)
        self._data.table_properties     = init_struct(TableProperties,  self._data.table_properties)
        self._data.table_shading        = init_struct(TableShading,     self._data.table_shading)
        self._data.table_borders        = init_struct(TableBorders,     self._data.table_borders)
        self._data.table_borders.left   = init_struct(TableBorder,      self._data.table_borders.left)
        self._data.table_borders.top    = init_struct(TableBorder,      self._data.table_borders.top)
        self._data.table_borders.right  = init_struct(TableBorder,      self._data.table_borders.right)
        self._data.table_borders.bottom = init_struct(TableBorder,      self._data.table_borders.bottom)
        self._data.cell_properties      = init_struct(CellProperties,   self._data.cell_properties)

        super().__init__(parent, "Базовый стиль документа")

    def _init_userinterface(self):
        # Текст
        self._box_text              = QGroupBox("Текст:")
        self._btn_text_font         = QPushButtonEx("Шрифт")
        self._btn_paragraph_format  = QPushButtonEx("Абзац")
        # Таблицы
        self._box_table             = QGroupBox("Таблицы:")
        ## Свойства таблицы
        self._btn_table_parameters  = QPushButtonEx("Параметры таблиц")
        self._btn_table_properties  = QPushButtonEx("Свойства таблиц")
        self._btn_table_borders     = QPushButtonEx("Границы и заливка")
        ## Ячейки
        self._lbl_alignment         = QLabel("Выравнивание текста ячеек:")
        self._lbl_h_alignment       = QLabel("Гориз.:")
        self._cbx_h_alignment       = QPresetComboBox()
        self._lbl_v_alignment       = QLabel("Верт.:")
        self._cbx_v_alignment       = QPresetComboBox()
        self._lbl_text_direction    = QLabel("Направ.:")
        self._cbx_text_direction    = QPresetComboBox()
        # Сохранение/отмена редактирования
        self._btn_accept            = QPushButton("Сохранить")
        self._btn_reject            = QPushButton("Отмена")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._btn_text_font,          0, 0)
        layout1.addWidget(self._btn_paragraph_format,   0, 1)
        self._box_text.setLayout(layout1)
        layout1.setContentsMargins(5, 5, 5, 5)

        layout2 = QGridLayout()
        layout2.addWidget(self._btn_table_parameters,   0, 0)
        layout2.addWidget(self._btn_table_properties,   0, 1)
        layout2.addWidget(self._btn_table_borders,      0, 2)

        layout3 = QGridLayout()
        layout3.addWidget(self._lbl_h_alignment,        0, 0)
        layout3.addWidget(self._cbx_h_alignment,        0, 1)
        layout3.addWidget(self._lbl_v_alignment,        0, 2)
        layout3.addWidget(self._cbx_v_alignment,        0, 3)
        layout3.addWidget(self._lbl_text_direction,     0, 4)
        layout3.addWidget(self._cbx_text_direction,     0, 5)

        layout4 = QGridLayout()
        layout4.addLayout(layout2,                      0, 0)
        layout4.addWidget(self._lbl_alignment,          1, 0)
        layout4.addLayout(layout3,                      2, 0)
        self._box_table.setLayout(layout4)
        layout4.setContentsMargins(5, 5, 5, 5)

        layout5 = QGridLayout()
        layout5.addWidget(self._btn_accept,             0, 0)
        layout5.addWidget(self._btn_reject,             0, 1)

        layout = QGridLayout()
        layout.addWidget(self._box_text,                0, 0)
        layout.addWidget(self._box_table,               1, 0)
        layout.addLayout(layout5,                       2, 0)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_text_font.clicked.connect(self._on_font_button)
        self._btn_paragraph_format.clicked.connect(self._on_format_button)
        self._btn_table_borders.clicked.connect(self._on_table_borders_button)
        self._btn_table_properties.clicked.connect(self._on_table_properties_button)
        self._btn_table_parameters.clicked.connect(self._on_table_parameters_button)
        self._btn_reject.clicked.connect(self.reject)
        self._btn_accept.clicked.connect(self.accept)

    def _setup_controls(self):
        self._cbx_h_alignment.a_presetHorizontalAlignment()
        self._cbx_v_alignment.a_presetVerticalAlignment()
        self._cbx_text_direction.a_presetTextDirection()

        self._cbx_text_direction.setCurrentIndex(self._data.cell_properties.text_direction)
        self._cbx_h_alignment.setCurrentIndex(self._data.cell_properties.h_alignment)
        self._cbx_v_alignment.setCurrentIndex(self._data.cell_properties.v_alignment)

        self._cbx_text_direction.setFixedWidth(125)
        self._cbx_h_alignment.setFixedWidth(125)
        self._cbx_v_alignment.setFixedWidth(125)

        self._update_button(self._btn_text_font,        TextFont,        self._data.text_font)
        self._update_button(self._btn_paragraph_format, ParagraphFormat, self._data.paragraph_format)
        self._update_button(self._btn_table_parameters, TableParameters, self._data.table_parameters)
        self._update_button(self._btn_table_properties, TableProperties, self._data.table_properties)
        self._update_borders_button()

    def _on_font_button(self):
        dialog = PopupTextFontDialog(self, self._data.text_font)
        point  = self._btn_text_font.mapToGlobal(self._btn_text_font.rect().bottomLeft())
        point.setX(point.x() - (dialog.width() - self._btn_text_font.width()) // 2)
        dialog.exec_(point)
        self._update_button(self._btn_text_font, TextFont, self._data.text_font)

    def _on_format_button(self):
        dialog = ParagraphFormatDialog(self, self._data.paragraph_format)
        if dialog.exec_():
            self._update_button(self._btn_paragraph_format, ParagraphFormat, self._data.paragraph_format)

    def _on_table_parameters_button(self):
        dialog = TableParametersDialog(self, self._data.table_parameters)
        if dialog.exec_():
            self._update_table_parameters_button()

    def _on_table_properties_button(self):
        dialog = TablePropertiesDialog(self, self._data.table_properties)
        if dialog.exec_():
            self._update_button(self._btn_table_properties, TableProperties, self._data.table_properties)

    def _on_table_borders_button(self):
        dialog = TableBordersAndShadingDialog(self, self._data.table_borders, self._data.table_shading)
        if dialog.exec_():
            self._update_borders_button()

    def _update_table_parameters_button(self):
        flag = self._data.table_parameters.use_spacing is not None and not self._data.table_parameters.use_spacing
        if flag and self._data.table_parameters.spacing is None:
            self._data.table_parameters.spacing = 0.0
        self._update_button(self._btn_table_parameters, TableParameters, self._data.table_parameters)

    def _update_borders_button(self):
        data = self._data.table_borders.left
        if  data.pattern == BorderPattern.AUTO or \
           (data.pattern == BorderPattern.NONE and data.width is None) or \
           (data.pattern >= BorderPattern.SINGLE and (data.color is None or data.width is None)):
            self._btn_table_borders.setChecked(False)
            return
        data = self._data.table_shading
        if  data.pattern == ShadingPattern.AUTO or (data.pattern != ShadingPattern.CLEAR and data.color is None):
            self._btn_table_borders.setChecked(False)
            return
        self._btn_table_borders.setChecked(True)

    @staticmethod
    def _update_button(_button, _type, _data):
        _button.setChecked(_data.compare(_type(), False))

    def _has_cell_properties(self):
        return self._cbx_text_direction.currentIndex()  != HorizontalAlignment.AUTO and \
               self._cbx_h_alignment.currentIndex()     != VerticalAlignment.AUTO   and \
               self._cbx_v_alignment.currentIndex()     != TextDirection.AUTO

    def accept(self):
        if self._btn_text_font.isChecked() and self._btn_paragraph_format.isChecked() and \
           self._btn_table_parameters.isChecked() and self._btn_table_properties.isChecked() and \
           self._btn_table_borders.isChecked() and self._has_cell_properties():
            self._data.cell_properties.text_direction = TextDirection(self._cbx_text_direction.currentIndex())
            self._data.cell_properties.h_alignment    = HorizontalAlignment(self._cbx_h_alignment.currentIndex())
            self._data.cell_properties.v_alignment    = VerticalAlignment(self._cbx_v_alignment.currentIndex())

            data = self._data.json()
            self._file.write_text(dumps(data))
            super().accept()
        else:
            text = "Установите все параметры в состояние отличное от значений по умолчанию"
            QMessageBox.warning(self, "Предупреждение", text, QMessageBox.Ok)