# constants.py
from word.dictionary    import Dict
from word.enums         import *


PT2CM = 2.54 / 72.0
XX2PT = 1 / 12
UNDEFINED = 9999999.0


WD_PARAGRAPH_ALIGNMENT_MAP = Dict({
    0: HorizontalAlignment.LEFT,
    1: HorizontalAlignment.CENTER,
    2: HorizontalAlignment.RIGHT,
    3: HorizontalAlignment.JUSTIFY,
    4: None,
    5: None,
    7: None,
    8: None,
    9: None
})


WD_OUTLINE_LEVEL_MAP = Dict({
    1: OutlineLevel.LEVEL_1,
    2: OutlineLevel.LEVEL_2,
    3: OutlineLevel.LEVEL_3,
    4: OutlineLevel.LEVEL_4,
    5: OutlineLevel.LEVEL_5,
    6: OutlineLevel.LEVEL_6,
    7: OutlineLevel.LEVEL_7,
    8: OutlineLevel.LEVEL_8,
    9: OutlineLevel.LEVEL_9,
   10: OutlineLevel.LEVEL_0
})


WD_LINE_SPACING_RULE_MAP = Dict({
    0: LineSpacingRule.SINGLE,
    1: LineSpacingRule.ONE_POINT_FIVE,
    2: LineSpacingRule.DOUBLE,
    3: LineSpacingRule.AT_LEAST,
    4: LineSpacingRule.EXACTLY,
    5: LineSpacingRule.MULTIPLE
})


WD_UNDERLINE_MAP = Dict({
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
})


WD_COLOR_INDEX_MAP = Dict({
    -1: None,
     0: ColorIndex.NONE,
     1: ColorIndex.BLACK,
     2: ColorIndex.BLUE,
     3: ColorIndex.TURQUOISE,
     4: ColorIndex.BRIGHT_GREEN,
     5: ColorIndex.PINK,
     6: ColorIndex.RED,
     7: ColorIndex.YELLOW,
     8: ColorIndex.WHITE,
     9: ColorIndex.DARK_BLUE,
    10: ColorIndex.TEAL,
    11: ColorIndex.GREEN,
    12: ColorIndex.VIOLET,
    13: ColorIndex.DARK_RED,
    14: ColorIndex.DARK_YELLOW,
    15: ColorIndex.GRAY_50,
    16: ColorIndex.GRAY_25
})


WD_CELL_VERTICAL_ALIGNMENT_MAP = Dict({
     0: VerticalAlignment.TOP,
     1: VerticalAlignment.CENTER,
     3: VerticalAlignment.BOTTOM
})


WD_TEXT_ORIENTATION_MAP = Dict({
     0: TextDirection.HORIZONTAL,
     1: None,
     2: TextDirection.VERTICAL_LEFT,
     3: TextDirection.VERTICAL_RIGHT,
     4: None,
     5: None
})


WD_TEXTURE_INDEX_MAP = Dict({
   -12: ShadingPattern.LIGHT_TRELLIS,
   -11: ShadingPattern.LIGHT_GRID,
   -10: ShadingPattern.LIGHT_DIAGONAL_UP,
    -9: ShadingPattern.LIGHT_DIAGONAL_DOWN,
    -8: ShadingPattern.LIGHT_VERTICAL,
    -7: ShadingPattern.LIGHT_HORIZONTAL,
    -6: ShadingPattern.DARK_TRELLIS,
    -5: ShadingPattern.DARK_GRID,
    -4: ShadingPattern.DARK_DIAGONAL_UP,
    -3: ShadingPattern.DARK_DIAGONAL_DOWN,
    -2: ShadingPattern.DARK_VERTICAL,
    -1: ShadingPattern.DARK_HORIZONTAL,
     0: ShadingPattern.CLEAR,
    25: None,
    50: ShadingPattern.TRANSPARENT_5,
    75: None,
   100: ShadingPattern.TRANSPARENT_10,
   125: ShadingPattern.TRANSPARENT_12,
   150: ShadingPattern.TRANSPARENT_15,
   175: None,
   200: ShadingPattern.TRANSPARENT_20,
   225: None,
   250: ShadingPattern.TRANSPARENT_25,
   275: None,
   300: ShadingPattern.TRANSPARENT_30,
   325: None,
   350: ShadingPattern.TRANSPARENT_35,
   375: ShadingPattern.TRANSPARENT_37,
   400: ShadingPattern.TRANSPARENT_40,
   425: None,
   450: ShadingPattern.TRANSPARENT_45,
   475: None,
   500: ShadingPattern.TRANSPARENT_50,
   525: None,
   550: ShadingPattern.TRANSPARENT_55,
   575: None,
   600: ShadingPattern.TRANSPARENT_60,
   625: ShadingPattern.TRANSPARENT_62,
   650: ShadingPattern.TRANSPARENT_65,
   675: None,
   700: ShadingPattern.TRANSPARENT_70,
   725: None,
   750: ShadingPattern.TRANSPARENT_75,
   775: None,
   800: ShadingPattern.TRANSPARENT_80,
   825: None,
   850: ShadingPattern.TRANSPARENT_85,
   875: ShadingPattern.TRANSPARENT_87,
   900: ShadingPattern.TRANSPARENT_90,
   925: None,
   950: ShadingPattern.TRANSPARENT_95,
   975: None,
  1000: ShadingPattern.SOLID
})


WD_LINE_STYLE_MAP = Dict({
     0: BorderPattern.NONE,
     1: BorderPattern.SINGLE,
     2: BorderPattern.DOTTED,
     3: BorderPattern.DASHED,
     4: BorderPattern.LONG_DASHED,
     5: BorderPattern.DOT_DASH,
     6: BorderPattern.DOT_DOT_DASH,
     7: BorderPattern.DOUBLE,
     8: BorderPattern.TRIPLE,
     9: BorderPattern.THIN_THICK_SMALL_GAP,
    10: BorderPattern.REVERSED_THIN_THICK_SMALL_GAP,
    11: BorderPattern.THIN_THICK_THIN_SMALL_GAP,
    12: BorderPattern.THIN_THICK_MEDIUM_GAP,
    13: BorderPattern.REVERSED_THIN_THICK_MEDIUM_GAP,
    14: BorderPattern.THIN_THICK_THIN_MEDIUM_GAP,
    15: BorderPattern.THIN_THICK_LARGE_GAP,
    16: BorderPattern.REVERSED_THIN_THICK_LARGE_GAP,
    17: BorderPattern.THIN_THICK_THIN_LARGE_GAP,
    18: BorderPattern.WAVE,
    19: BorderPattern.DOUBLE_WAVE,
    20: BorderPattern.DASH_DOT_STROKED,
    21: BorderPattern.THREE_D_EMBOSS,
    22: BorderPattern.THREE_D_ENGRAVE,
    23: BorderPattern.OUTSET,
    24: BorderPattern.INSET
})


class WD_PREFERRED_WIDTH_TYPE(IntEnum):                                                                                 # noqa
    AUTO        = 1
    PERCENT     = 2
    POINTS      = 3