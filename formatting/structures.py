# formatting/structures.py - список структур и перечислений, относящихся к форматированию документа
from classes.json_struct    import json_struct, JsonStructProxy, JsonTypedListProxy
from word.structures        import *


class FormattingWarning:
    NONE                                            =  0
    NO_NAME                                         =  1
    NO_TYPE                                         =  2
    NO_FIELDS                                       =  3
    NO_FORMAT                                       =  4

# ======== ========= ========= ========= ========= ========= ========= =========

class TextCase(IntEnum):
    AUTO                                            = -1
    DEFAULT                                         =  0
    UPPER_CASE                                      =  1
    LOWER_CASE                                      =  2
    CAMEL_CASE                                      =  3
    SNAKE_CASE                                      =  4
    KEBAB_CASE                                      =  5
    SWAP_CASE                                       =  6


class LineAction(IntEnum):
    NONE                                            = -1
    APPEND                                          =  0
    REMOVE                                          =  1


class LineActionPlace(IntEnum):
    BEFORE                                          =  0
    CURRENT                                         =  1
    AFTER                                           =  2

# ======== ========= ========= ========= ========= ========= ========= =========

@json_struct
class TextManipulation(JsonStructProxy):
    text:               str                         = None
    action:             LineAction                  = LineAction.NONE
    place:              LineActionPlace             = LineActionPlace.BEFORE
    count:              int                         = 0


@json_struct
class SourceFormat(JsonStructProxy):
    check_paragraphs:   bool                        = True
    check_tables:       bool                        = True
    v_alignment:        VerticalAlignment           = VerticalAlignment.AUTO
    text_direction:     TextDirection               = TextDirection.AUTO
    regex:              str                         = None
    regex_ignore_case:  bool                        = True
    font:               TextFont                    = None
    paragraph:          ParagraphFormat             = None


@json_struct
class TargetFormat(JsonStructProxy):
    v_alignment:        VerticalAlignment           = VerticalAlignment.AUTO
    text_direction:     TextDirection               = TextDirection.AUTO
    text_case:          TextCase                    = TextCase.AUTO
    font:               TextFont                    = None
    paragraph:          ParagraphFormat             = None
    manipulation:       TextManipulation            = None


@json_struct
class FormattingParagraph(JsonStructProxy):
    src:                SourceFormat                = None
    dst:                TargetFormat                = None

# ======== ========= ========= ========= ========= ========= ========= =========

@json_struct
class Span(JsonStructProxy):
    start:              int                         = None
    end:                int                         = None

    def __init__(self, arg1, arg2=None):
        if isinstance(arg1, dict):
            super().__init__(arg1)
        else:
            super().__init__({"start": arg1, "end": arg2})

    def iter(self, min_value, max_value):
        assert min_value is not None and max_value is not None
        start = min_value if self.start is None else max(self.start, min_value)
        end   = max_value if self.end   is None else min(self.end,   max_value)
        for value in range(start, end):
            yield value


@json_struct
class RangeProperties(JsonStructProxy):
    rows:               JsonTypedListProxy[Span]
    cols:               JsonTypedListProxy[Span]
    h_alignment:        HorizontalAlignment         = HorizontalAlignment.AUTO
    v_alignment:        VerticalAlignment           = VerticalAlignment.AUTO
    text_direction:     TextDirection               = TextDirection.AUTO
    rows_height:        float                       = None
    cols_width:         float                       = None


@json_struct
class FormattingTable(JsonStructProxy):
    table_parameters:   TableParameters             = None
    table_properties:   TableProperties             = None
    range_properties:   RangeProperties             = None
    range_borders:      TableBorders                = None
    range_shading:      TableShading                = None
    remove_all:         bool                        = False

# ======== ========= ========= ========= ========= ========= ========= =========

@json_struct
class FormattingImage(JsonStructProxy):
    remove_all:         bool                        = False
    autofit:            bool                        = None
    width:              float                       = None
    height:             float                       = None
    paragraph_format:   ParagraphFormat             = None

# ======== ========= ========= ========= ========= ========= ========= =========

class FormattingItemType(IntEnum):
    NONE                                            = -1
    PARAGRAPH                                       =  0
    TABLE                                           =  1
    IMAGE                                           =  2


@json_struct
class FormattingItem(JsonStructProxy):
    name:               str                         = None
    type:               FormattingItemType          = FormattingItemType.PARAGRAPH
    # Вкладки
    paragraph:          FormattingParagraph         = None
    table:              FormattingTable             = None
    image:              FormattingImage             = None

# ======== ========= ========= ========= ========= ========= ========= =========

@json_struct
class FormattingFile(JsonStructProxy):
    items:              JsonTypedListProxy[FormattingItem]