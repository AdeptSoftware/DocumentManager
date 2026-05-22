# structures.py
from classes.json_struct    import json_struct, JsonStructProxy
from word.enums             import *


@json_struct
class TextFont(JsonStructProxy):
    name:                   str                 = None
    size:                   float               = None
    bold:                   bool                = None
    italic:                 bool                = None
    underline:              UnderlineType       = UnderlineType.AUTO
    strikethrough:          StrikethroughType   = StrikethroughType.AUTO
    subscript:              bool                = None
    superscript:            bool                = None
    text_color:             int                 = None
    underline_color:        int                 = None
    highlight_index:        ColorIndex          = ColorIndex.NONE


@json_struct
class ParagraphFormat(JsonStructProxy):
    h_alignment:            HorizontalAlignment = HorizontalAlignment.AUTO
    outline_level:          OutlineLevel        = OutlineLevel.AUTO
    left_indent:            float               = None                                                                  # см
    right_indent:           float               = None                                                                  # см
    special_indent:         float               = None                                                                  # см
    special_indent_type:    SpecialIndentType   = SpecialIndentType.AUTO
    before_spacing:         float               = None                                                                  # пт
    after_spacing:          float               = None                                                                  # пт
    line_spacing:           float               = None                                                                  #[пт]/строки
    line_spacing_rule:      LineSpacingRule     = LineSpacingRule.AUTO


@json_struct
class Margins(JsonStructProxy):
    left:                   float               = None                                                                  # см
    top:                    float               = None                                                                  # см
    right:                  float               = None                                                                  # см
    bottom:                 float               = None                                                                  # см


@json_struct
class TableParameters(JsonStructProxy):
    margins:                Margins             = None
    spacing:                float               = None                                                                  # см
    use_spacing:            bool                = None
    autofit:                bool                = None


@json_struct
class TableProperties(JsonStructProxy):
    preferred_width:        float               = None                                                                  # см
    indent_left:            float               = None                                                                  # см
    alignment:              HorizontalAlignment = HorizontalAlignment.AUTO


@json_struct
class TableBorder(JsonStructProxy):
    pattern:                BorderPattern       = BorderPattern.AUTO
    color:                  int                 = None
    width:                  float               = None                                                                  # пт


@json_struct
class TableBorders(JsonStructProxy):
    left:                   TableBorder         = None
    top:                    TableBorder         = None
    right:                  TableBorder         = None
    bottom:                 TableBorder         = None


@json_struct
class TableShading(JsonStructProxy):
    pattern:                ShadingPattern      = ShadingPattern.AUTO
    color:                  int                 = None

# ======== ========= ========= ========= ========= ========= ========= =========

@json_struct
class CellProperties(JsonStructProxy):
    h_alignment:            HorizontalAlignment = HorizontalAlignment.AUTO
    v_alignment:            VerticalAlignment   = VerticalAlignment.AUTO
    text_direction:         TextDirection       = TextDirection.AUTO


@json_struct
class WordStyleFile(JsonStructProxy):
    text_font:              TextFont            = None
    paragraph_format:       ParagraphFormat     = None
    table_format:           ParagraphFormat     = None
    table_parameters:       TableParameters     = None
    table_properties:       TableProperties     = None
    table_borders:          TableBorders        = None
    table_shading:          TableShading        = None
    cell_properties:        CellProperties      = None