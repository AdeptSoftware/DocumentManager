# tab_formatting_table.py
from PyQt5.QtWidgets                            import QGridLayout, QVBoxLayout, QLabel, QGroupBox, QCheckBox
from formatting.dialogs.dialog_table_borders    import TableBordersAndShadingDialog, TableBorders, TableShading
from formatting.dialogs.dialog_table_parameters import TableParametersDialog, TableParameters
from formatting.dialogs.dialog_table_properties import TablePropertiesDialog, TableProperties
from formatting.structures                      import TextDirection, HorizontalAlignment, VerticalAlignment
from formatting.structures                      import FormattingTable, FormattingWarning, RangeProperties, TableBorder
from classes.qt.composite_objects               import QAbstractCompositeWidget
from classes.qt.span_line_edit                  import QSpanLineEdit
from classes.qt.spin_box_ex                     import QSpinBoxEx
from classes.qt.push_button_ex                  import QPushButtonEx
from classes.qt.preset_combo_box                import QPresetComboBox
from formatting.utils                           import *


def _convert_ranges_to_text(spans):
    items = [ f"{s.start}{'+' if s.end is None else ('' if s.start == s.end else f'-{s.end}')}" for s in spans ]
    return ', '.join(items)


class FormattingTableTab(QAbstractCompositeWidget):
    def __init__(self, parent, data: FormattingTable):
        assert data is not None
        self._data                      = data
        self._data.range_properties     = init_struct(RangeProperties, self._data.range_properties)
        self._data.table_parameters     = init_struct(TableParameters, self._data.table_parameters)
        self._data.table_properties     = init_struct(TableProperties, self._data.table_properties)
        self._data.range_borders        = init_struct(TableBorders,    self._data.range_borders)
        self._data.range_shading        = init_struct(TableShading,    self._data.range_shading)
        super().__init__(parent)

    def _init_userinterface(self):
        # Форматирование параметров таблиц
        self._lbl_tables                = QLabel("Таблицы:")
        self._chk_table_remove_all      = QCheckBox("Удалить все")
        self._btn_table_parameters      = QPushButtonEx("Параметры таблиц")
        self._btn_table_properties      = QPushButtonEx("Свойства таблиц")
        # Форматирование отдельных ячеек таблицы
        self._box_range                 = QGroupBox("Для диапазона ячеек:")
        ## Строки
        self._lbl_range_rows            = QLabel("Строки:")
        self._txt_range_rows            = QSpanLineEdit()
        self._lbl_rows_height           = QLabel("Высота:")
        self._spn_rows_height           = QSpinBoxEx()
        ## Столбцы
        self._lbl_range_cols            = QLabel("Столбцы:")
        self._txt_range_cols            = QSpanLineEdit()
        self._lbl_cols_width            = QLabel("Ширина:")
        self._spn_cols_width            = QSpinBoxEx()
        ## Выравнивание
        self._lbl_alignment             = QLabel("Выравнивание текста:")
        self._lbl_h_alignment           = QLabel("Гориз.:")
        self._cbx_h_alignment           = QPresetComboBox()
        self._lbl_v_alignment           = QLabel("Верт.:")
        self._cbx_v_alignment           = QPresetComboBox()
        self._lbl_text_direction        = QLabel("Направ.:")
        self._cbx_text_direction        = QPresetComboBox()
        # Границы и заливка
        self._btn_range_borders         = QPushButtonEx("Границы и заливка ячеек")

    def _setup_layouts(self):
        layout1 = QGridLayout()
        layout1.addWidget(self._lbl_tables,             0, 0)
        layout1.addWidget(self._chk_table_remove_all,   0, 1)
        layout1.addWidget(self._btn_table_parameters,   0, 2)
        layout1.addWidget(self._btn_table_properties,   0, 3)
        layout1.setContentsMargins(7, 0, 0, 0)

        layout2 = QGridLayout()
        layout2.addWidget(self._lbl_range_rows,         0, 0)
        layout2.addWidget(self._txt_range_rows,         0, 1)
        layout2.addWidget(self._lbl_rows_height,        0, 2)
        layout2.addWidget(self._spn_rows_height,        0, 3)
        layout2.addWidget(self._lbl_range_cols,         1, 0)
        layout2.addWidget(self._txt_range_cols,         1, 1)
        layout2.addWidget(self._lbl_cols_width,         1, 2)
        layout2.addWidget(self._spn_cols_width,         1, 3)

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
        layout4.addWidget(self._btn_range_borders,      3, 0)
        self._box_range.setLayout(layout4)
        layout4.setContentsMargins(5, 0, 5, 5)
        layout4.setSpacing(5)

        layout = QVBoxLayout()
        layout.addLayout(layout1)
        layout.addWidget(self._box_range)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)
        layout.addStretch()
        self.setLayout(layout)

    def _init_callbacks(self):
        self._btn_range_borders.clicked.connect(self._on_borders_and_fill)
        self._btn_table_parameters.clicked.connect(self._on_table_parameters)
        self._btn_table_properties.clicked.connect(self._on_table_properties)

    def _setup_controls(self):
        self._txt_range_rows.setPlaceholderText("[Все] Можно задать конкретные: 1, 3, 5-12, 19+")
        self._txt_range_cols.setPlaceholderText("[Все] Можно задать конкретные: 2-3, 7, 10, 12+")
        self._cbx_h_alignment.a_presetHorizontalAlignment()
        self._cbx_v_alignment.a_presetVerticalAlignment()
        self._cbx_text_direction.a_presetTextDirection()

        self._lbl_tables.setFixedWidth(94)
        self._chk_table_remove_all.setFixedWidth(104)
        self._cbx_text_direction.setFixedWidth(125)
        self._cbx_h_alignment.setFixedWidth(125)
        self._cbx_v_alignment.setFixedWidth(125)
        self._spn_rows_height.setFixedWidth(125)
        self._spn_cols_width.setFixedWidth(125)
        self._lbl_range_rows.setFixedWidth(55)
        self._lbl_range_cols.setFixedWidth(55)
        self._lbl_h_alignment.setFixedWidth(55)
        self._lbl_text_direction.setFixedWidth(53)

        self._lbl_v_alignment.setContentsMargins(20, 0, 0, 0)

        self._cbx_text_direction.setCurrentIndex(self._data.range_properties.text_direction)
        self._cbx_h_alignment.setCurrentIndex(self._data.range_properties.h_alignment)
        self._cbx_v_alignment.setCurrentIndex(self._data.range_properties.v_alignment)
        self._spn_rows_height.setValue(self._data.range_properties.rows_height)
        self._spn_cols_width.setValue(self._data.range_properties.cols_width)
        self._chk_table_remove_all.setChecked(self._data.remove_all)

        self._txt_range_rows.setText(_convert_ranges_to_text(self._data.range_properties.rows))
        self._txt_range_cols.setText(_convert_ranges_to_text(self._data.range_properties.cols))

        update_checkable_button(self._btn_table_parameters, TableParameters, self._data.table_parameters)
        update_checkable_button(self._btn_table_properties, TableProperties, self._data.table_properties)
        self._update_range_border_fill_button()

    def _update_range_border_fill_button(self):
        equal = self._data.range_shading.compare(TableShading())
        if not self._data.range_borders.compare(TableBorders()):
            if equal and self._data.range_borders.left is not None:
                equal = self._data.range_borders.left.compare(TableBorder())
            if equal and self._data.range_borders.top is not None:
                equal = self._data.range_borders.top.compare(TableBorder())
            if equal and self._data.range_borders.right is not None:
                equal = self._data.range_borders.right.compare(TableBorder())
            if equal and self._data.range_borders.bottom is not None:
                equal = self._data.range_borders.bottom.compare(TableBorder())
        self._btn_range_borders.setChecked(not equal)

    def _on_table_parameters(self):
        dialog = TableParametersDialog(self, self._data.table_parameters)
        if dialog.exec_():
            update_checkable_button(self._btn_table_parameters, TableParameters, self._data.table_parameters)

    def _on_table_properties(self):
        dialog = TablePropertiesDialog(self, self._data.table_properties)
        if dialog.exec_():
            update_checkable_button(self._btn_table_properties, TableProperties, self._data.table_properties)

    def _on_borders_and_fill(self):
        dialog = TableBordersAndShadingDialog(self, self._data.range_borders, self._data.range_shading)
        if dialog.exec_():
            self._update_range_border_fill_button()

    def a_checkData(self) -> FormattingWarning:
        self._update()
        if (self._data.table_parameters.compare(TableParameters()) and
            self._data.table_properties.compare(TableProperties()) and
            self._data.range_properties.compare(RangeProperties()) and
            self._data.range_borders.compare(TableBorders()) and
            self._data.range_shading.compare(TableShading())):
            if not self._data.remove_all:
                return FormattingWarning.NO_FORMAT
        return FormattingWarning.NONE

    def _update(self):
        self._data.range_properties.h_alignment     = HorizontalAlignment(self._cbx_h_alignment.currentIndex())
        self._data.range_properties.v_alignment     = VerticalAlignment(self._cbx_v_alignment.currentIndex())
        self._data.range_properties.text_direction  = TextDirection(self._cbx_text_direction.currentIndex())
        self._data.range_properties.rows_height     = self._spn_rows_height.value()
        self._data.range_properties.cols_width      = self._spn_cols_width.value()
        self._data.remove_all                       = self._chk_table_remove_all.isChecked()

        self._data.range_properties.rows.clear()
        self._data.range_properties.cols.clear()
        self._data.range_properties.rows.append(self._txt_range_rows.a_getSpans())
        self._data.range_properties.cols.append(self._txt_range_cols.a_getSpans())