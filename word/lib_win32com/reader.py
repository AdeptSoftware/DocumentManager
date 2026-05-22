# reader.py             https://learn.microsoft.com/ru-ru/office/vba/api/overview/
from win32com           import client
from word.color         import Color
from word.structures    import *


WD_UNDERLINE_MAP = {
     0: UnderlineType.NONE,
     1: UnderlineType.SINGLE,
     2: UnderlineType.WORDS,
     3: UnderlineType.DOUBLE,
     4: UnderlineType.DOTTED,
     6: UnderlineType.THICK,
     7: UnderlineType.DASH,
     9: UnderlineType.DOT_DASH,
    10: UnderlineType.DOT_DOT_DASH,
    11: UnderlineType.WAVY,
    20: UnderlineType.DOTTED_HEAVY,
    23: UnderlineType.DASH_HEAVY,
    25: UnderlineType.DOT_DASH_HEAVY,
    26: UnderlineType.DOT_DOT_DASH_HEAVY,
    27: UnderlineType.WAVY_HEAVY,
    39: UnderlineType.DASH_LONG,
    43: UnderlineType.WAVY_DOUBLE,
    55: UnderlineType.DASH_LONG_HEAVY
}


class WordBaseStyleReader(WordStyleFile):
    """ Класс взаимодействующий с COM-объектом MS Word для получения значений по умолчанию для конкретного документа """
    _PT2CM = 2.54 / 72.0
    _XX2PT = 1 / 12

    def __init__(self):
        super().__init__()
        self.text_font          = TextFont()
        self.paragraph_format   = ParagraphFormat()
        self.table_format       = ParagraphFormat()
        self.table_parameters   = TableParameters()
        self.table_properties   = TableProperties()
        self.table_borders      = TableBorders()
        self.table_shading      = TableShading()
        self.cell_properties    = CellProperties()

    def open(self, filename: str):
        word                    = client.Dispatch("Word.Application")
        opened                  = word.Visible

        error                   = None
        document                = word.Documents.Open(filename)
        doc                     = word.Documents.Add(Template=document.AttachedTemplate.FullName)

        try:
            self._read(doc)
        except Exception as e:
            error = e

        doc.Close(False)
        if not opened:
            document.Close()
            word.Quit()

        if error:
            raise error

    def _read(self, document):
        paragraph = document.Paragraphs.Add()
        selected  = paragraph.Range.Characters(1)
        self._read_default_text_font(selected.Font)
        self._read_default_paragraph_format(self.paragraph_format, paragraph.Format)

        table = document.Tables.Add(selected, 1, 1)
        cell  = table.Cell(1, 1)
        self._read_default_paragraph_format(self.table_format, cell.Range.ParagraphFormat)
        self._read_default_table_parameters(table)
        self._read_default_table_properties(table)
        self._read_default_border_properties(table)
        self._read_default_shading_properties(cell)
        self._read_default_cell_properties(cell)

        self._set_word_defaults()

    def _read_default_text_font(self, f):
        self.text_font.name             = f.Name
        self.text_font.size             = f.Size
        self.text_font.bold             = bool(f.Bold)
        self.text_font.italic           = bool(f.Italic)
        self.text_font.underline        = WD_UNDERLINE_MAP.get(f.Underline)
        self.text_font.strikethrough    = StrikethroughType(bool(f.StrikeThrough) + bool(f.DoubleStrikeThrough)*2)
        self.text_font.subscript        = bool(f.Subscript)
        self.text_font.superscript      = bool(f.Superscript)
        self.text_font.text_color       = int(Color.fromBGR(f.TextColor.RGB | 0xFF000000))
        self.text_font.underline_color  = int(Color.fromBGR(f.UnderlineColor))
        self.text_font.highlight_index  = ColorIndex(f.ColorIndex)

    def _read_default_paragraph_format(self, p_format, f):
        p_format.h_alignment            = HorizontalAlignment(f.Alignment)
        p_format.outline_level          = OutlineLevel.LEVEL_0 if f.OutlineLevel > 9 else OutlineLevel(f.outline_level)
        p_format.left_indent            = self._PT2CM * f.LeftIndent
        p_format.right_indent           = self._PT2CM * f.RightIndent
        p_format.special_indent         = self._PT2CM * f.FirstLineIndent
        p_format.special_indent_type    = SpecialIndentType(2 if f.FirstLineIndent < 0 else bool(f.FirstLineIndent))
        p_format.before_spacing         = f.SpaceBefore
        p_format.after_spacing          = f.SpaceAfter
        p_format.line_spacing           = f.LineSpacing * self._XX2PT
        p_format.line_spacing_rule      = LineSpacingRule(f.LineSpacingRule)

    def _read_default_table_parameters(self, t):
        margins                         = Margins()
        margins.left                    = self._PT2CM * t.LeftPadding
        margins.top                     = self._PT2CM * t.TopPadding
        margins.right                   = self._PT2CM * t.RightPadding
        margins.bottom                  = self._PT2CM * t.BottomPadding

        params                          = self.table_parameters
        params.margins                  = margins
        params.autofit                  = t.AllowAutoFit
        params.spacing                  = t.Spacing * self._PT2CM
        params.use_spacing              = t.Spacing > 0                                                                 # specific

    def _read_default_table_properties(self, t):
        props                           = self.table_properties
        props.indent_left               = self._PT2CM * t.Rows.LeftIndent
        props.preferred_width           = self._PT2CM * t.PreferredWidth
        props.alignment                 = HorizontalAlignment(t.Rows.Alignment)

    def _read_default_border_properties(self, t):
        def extract(b):
            border                      = TableBorder()
            border.pattern              = BorderPattern(b.LineStyle)
            border.width                = float(b.LineWidth) / 8.0
            border.color                = int(Color.fromBGR(b.Color))
            return border

        t.Borders.Enable                = True
        self.table_borders.top          = extract(t.Borders(1))
        self.table_borders.left         = extract(t.Borders(2))
        self.table_borders.bottom       = extract(t.Borders(3))
        self.table_borders.right        = extract(t.Borders(4))

    def _read_default_shading_properties(self, c):
        self.table_shading.pattern      = ShadingPattern(c.Shading.Texture)
        self.table_shading.color        = int(Color.fromBGR(c.Shading.BackgroundPatternColor))

    def _read_default_cell_properties(self, c):
        props                           = self.cell_properties
        props.h_alignment               = HorizontalAlignment(c.Range.ParagraphFormat.Alignment)
        props.v_alignment               = VerticalAlignment(c.VerticalAlignment)
        props.text_direction            = TextDirection(c.Range.Orientation)

    def _set_word_defaults(self):
        # Нужно придумать откуда их можно извлечь
        fmt                             = self.paragraph_format
        fmt.h_alignment                 = HorizontalAlignment.LEFT
        fmt.line_spacing_rule           = LineSpacingRule.SINGLE
        fmt.line_spacing                = 1.0
        fmt.special_indent              = 0.0
        fmt.special_indent_type         = SpecialIndentType.NONE
        fmt.after_spacing               = 8.0

        fmt                             = self.table_format
        fmt.h_alignment                 = HorizontalAlignment.LEFT
        fmt.line_spacing_rule           = LineSpacingRule.SINGLE
        fmt.line_spacing                = 1.0
