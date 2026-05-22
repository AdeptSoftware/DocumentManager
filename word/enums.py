# enums.py
from enum import IntEnum


class UnderlineType(IntEnum):
    AUTO                                            = -1
    NONE                                            =  0
    WORDS                                           =  1
    SINGLE                                          =  2
    DOUBLE                                          =  3
    DOTTED                                          =  4
    DASH                                            =  5
    DASH_LONG                                       =  6
    DOT_DASH                                        =  7
    DOT_DOT_DASH                                    =  8
    WAVY                                            =  9
    WAVY_DOUBLE                                     = 10
    THICK                                           = 11
    DOTTED_HEAVY                                    = 12
    DASH_HEAVY                                      = 13
    DASH_LONG_HEAVY                                 = 14
    DOT_DASH_HEAVY                                  = 15
    DOT_DOT_DASH_HEAVY                              = 16
    WAVY_HEAVY                                      = 17


class StrikethroughType(IntEnum):
    AUTO                                            = -1
    NONE                                            =  0
    SINGLE                                          =  1
    DOUBLE                                          =  2


class ShadingPattern(IntEnum):
    AUTO                                            = -1
    CLEAR                                           =  0
    SOLID                                           =  1
    TRANSPARENT_5                                   =  2
    TRANSPARENT_10                                  =  3
    TRANSPARENT_12                                  =  4
    TRANSPARENT_15                                  =  5
    TRANSPARENT_20                                  =  6
    TRANSPARENT_25                                  =  7
    TRANSPARENT_30                                  =  8
    TRANSPARENT_35                                  =  9
    TRANSPARENT_37                                  = 10
    TRANSPARENT_40                                  = 11
    TRANSPARENT_45                                  = 12
    TRANSPARENT_50                                  = 13
    TRANSPARENT_55                                  = 14
    TRANSPARENT_60                                  = 15
    TRANSPARENT_62                                  = 16
    TRANSPARENT_65                                  = 17
    TRANSPARENT_70                                  = 18
    TRANSPARENT_75                                  = 19
    TRANSPARENT_80                                  = 20
    TRANSPARENT_85                                  = 21
    TRANSPARENT_87                                  = 22
    TRANSPARENT_90                                  = 23
    TRANSPARENT_95                                  = 24
    DARK_HORIZONTAL                                 = 25
    DARK_VERTICAL                                   = 26
    DARK_DIAGONAL_DOWN                              = 27
    DARK_DIAGONAL_UP                                = 28
    DARK_GRID                                       = 29
    DARK_TRELLIS                                    = 30
    LIGHT_HORIZONTAL                                = 31
    LIGHT_VERTICAL                                  = 32
    LIGHT_DIAGONAL_DOWN                             = 33
    LIGHT_DIAGONAL_UP                               = 34
    LIGHT_GRID                                      = 35
    LIGHT_TRELLIS                                   = 36


class ColorIndex(IntEnum):
    NONE                                            = -1
    YELLOW                                          =  0
    BRIGHT_GREEN                                    =  1
    TURQUOISE                                       =  2
    PINK                                            =  3
    BLUE                                            =  4
    RED                                             =  5
    DARK_BLUE                                       =  6
    TEAL                                            =  7
    GREEN                                           =  8
    VIOLET                                          =  9
    DARK_RED                                        = 10
    DARK_YELLOW                                     = 11
    GRAY_50                                         = 12
    GRAY_25                                         = 13
    BLACK                                           = 14
    WHITE                                           = 15


class VerticalAlignment(IntEnum):
    AUTO                                            = -1
    TOP                                             =  0
    CENTER                                          =  1
    BOTTOM                                          =  2


class HorizontalAlignment(IntEnum):
    AUTO                                            = -1
    LEFT                                            =  0
    CENTER                                          =  1
    RIGHT                                           =  2
    JUSTIFY                                         =  3


class LineSpacingRule(IntEnum):
    AUTO                                            = -1
    SINGLE                                          =  0
    ONE_POINT_FIVE                                  =  1
    DOUBLE                                          =  2
    AT_LEAST                                        =  3
    EXACTLY                                         =  4
    MULTIPLE                                        =  5


class OutlineLevel(IntEnum):
    AUTO                                            = -1
    LEVEL_0                                         =  0
    LEVEL_1                                         =  1
    LEVEL_2                                         =  2
    LEVEL_3                                         =  3
    LEVEL_4                                         =  4
    LEVEL_5                                         =  5
    LEVEL_6                                         =  6
    LEVEL_7                                         =  7
    LEVEL_8                                         =  8
    LEVEL_9                                         =  9


class TextDirection(IntEnum):
    AUTO                                            = -1
    HORIZONTAL                                      =  0
    VERTICAL_LEFT                                   =  1
    VERTICAL_RIGHT                                  =  2


class BorderPattern(IntEnum):
    AUTO                                            = -1
    NONE                                            =  0
    SINGLE                                          =  1
    DOTTED                                          =  2
    DASHED                                          =  3
    LONG_DASHED                                     =  4
    DOT_DASH                                        =  5
    DOT_DOT_DASH                                    =  6
    DOUBLE                                          =  7
    TRIPLE                                          =  8
    THIN_THICK_SMALL_GAP                            =  9
    REVERSED_THIN_THICK_SMALL_GAP                   = 10
    THIN_THICK_THIN_SMALL_GAP                       = 11
    THIN_THICK_MEDIUM_GAP                           = 12
    REVERSED_THIN_THICK_MEDIUM_GAP                  = 13
    THIN_THICK_THIN_MEDIUM_GAP                      = 14
    THIN_THICK_LARGE_GAP                            = 15
    REVERSED_THIN_THICK_LARGE_GAP                   = 16
    THIN_THICK_THIN_LARGE_GAP                       = 17
    WAVE                                            = 18
    DOUBLE_WAVE                                     = 19
    DASH_DOT_STROKED                                = 20
    THREE_D_EMBOSS                                  = 21
    THREE_D_ENGRAVE                                 = 22
    OUTSET                                          = 23
    INSET                                           = 24


class SpecialIndentType(IntEnum):
    AUTO                                            = -1
    NONE                                            =  0
    INDENT                                          =  1
    OUTDENT                                         =  2