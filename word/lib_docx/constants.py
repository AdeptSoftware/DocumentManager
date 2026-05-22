# constants,py
from docx.enum.text                         import WD_LINE_SPACING, WD_PARAGRAPH_ALIGNMENT, WD_UNDERLINE, WD_COLOR_INDEX
from docx.enum.table                        import WD_CELL_VERTICAL_ALIGNMENT
from word.enums                             import *
from word.dictionary                        import Dict


WD_PARAGRAPH_ALIGNMENT_MAP = Dict({
    WD_PARAGRAPH_ALIGNMENT.LEFT:            HorizontalAlignment.LEFT,
    WD_PARAGRAPH_ALIGNMENT.CENTER:          HorizontalAlignment.CENTER,
    WD_PARAGRAPH_ALIGNMENT.RIGHT:           HorizontalAlignment.RIGHT,
    WD_PARAGRAPH_ALIGNMENT.JUSTIFY:         HorizontalAlignment.JUSTIFY
#   WD_PARAGRAPH_ALIGNMENT.DISTRIBUTE:      None,
#   WD_PARAGRAPH_ALIGNMENT.JUSTIFY_MED:     None,
#   WD_PARAGRAPH_ALIGNMENT.JUSTIFY_HI:      None,
#   WD_PARAGRAPH_ALIGNMENT.JUSTIFY_LOW:     None,
#   WD_PARAGRAPH_ALIGNMENT.THAI_JUSTIFY:    None
})


WD_CELL_VERTICAL_ALIGNMENT_MAP = Dict({
    WD_CELL_VERTICAL_ALIGNMENT.TOP:         VerticalAlignment.TOP,
    WD_CELL_VERTICAL_ALIGNMENT.CENTER:      VerticalAlignment.CENTER,
    WD_CELL_VERTICAL_ALIGNMENT.BOTTOM:      VerticalAlignment.BOTTOM
#   WD_CELL_VERTICAL_ALIGNMENT.BOTH:        None
})


WD_TEXT_ORIENTATION_MAP = Dict({
    "tbRl":                                 TextDirection.VERTICAL_RIGHT,
    "btLr":                                 TextDirection.VERTICAL_LEFT,
    "tbRlv":                                TextDirection.HORIZONTAL
})


WD_SPECIAL_INDENT_TYPE_MAP = Dict({
    0:                                      SpecialIndentType.NONE,
    1:                                      SpecialIndentType.INDENT,
    2:                                      SpecialIndentType.OUTDENT
})


WD_LINE_SPACING_MAP = Dict({
    WD_LINE_SPACING.SINGLE:                 LineSpacingRule.SINGLE,
    WD_LINE_SPACING.ONE_POINT_FIVE:         LineSpacingRule.ONE_POINT_FIVE,
    WD_LINE_SPACING.DOUBLE:                 LineSpacingRule.DOUBLE,
    WD_LINE_SPACING.AT_LEAST:               LineSpacingRule.AT_LEAST,
    WD_LINE_SPACING.EXACTLY:                LineSpacingRule.EXACTLY,
    WD_LINE_SPACING.MULTIPLE:               LineSpacingRule.MULTIPLE
})


WD_COLOR_INDEX_MAP = Dict({
    None:                                   ColorIndex.NONE,
    WD_COLOR_INDEX.BLACK:                   ColorIndex.BLACK,
    WD_COLOR_INDEX.BLUE:                    ColorIndex.BLUE,
    WD_COLOR_INDEX.BRIGHT_GREEN:            ColorIndex.BRIGHT_GREEN,
    WD_COLOR_INDEX.DARK_BLUE:               ColorIndex.DARK_BLUE,
    WD_COLOR_INDEX.DARK_RED:                ColorIndex.DARK_RED,
    WD_COLOR_INDEX.DARK_YELLOW:             ColorIndex.DARK_YELLOW,
    WD_COLOR_INDEX.GRAY_25:                 ColorIndex.GRAY_25,
    WD_COLOR_INDEX.GRAY_50:                 ColorIndex.GRAY_50,
    WD_COLOR_INDEX.GREEN:                   ColorIndex.GREEN,
    WD_COLOR_INDEX.PINK:                    ColorIndex.PINK,
    WD_COLOR_INDEX.RED:                     ColorIndex.RED,
    WD_COLOR_INDEX.TEAL:                    ColorIndex.TEAL,
    WD_COLOR_INDEX.TURQUOISE:               ColorIndex.TURQUOISE,
    WD_COLOR_INDEX.VIOLET:                  ColorIndex.VIOLET,
    WD_COLOR_INDEX.WHITE:                   ColorIndex.WHITE,
    WD_COLOR_INDEX.YELLOW:                  ColorIndex.YELLOW
})


WD_UNDERLINE_MAP = Dict({
    WD_UNDERLINE.NONE:                      UnderlineType.NONE,
    WD_UNDERLINE.WORDS:                     UnderlineType.WORDS,
    WD_UNDERLINE.SINGLE:                    UnderlineType.SINGLE,
    WD_UNDERLINE.DOUBLE:                    UnderlineType.DOUBLE,
    WD_UNDERLINE.DOTTED:                    UnderlineType.DOTTED,
    WD_UNDERLINE.DASH:                      UnderlineType.DASH,
    WD_UNDERLINE.DASH_LONG:                 UnderlineType.DASH_LONG,
    WD_UNDERLINE.DOT_DASH:                  UnderlineType.DOT_DASH,
    WD_UNDERLINE.DOT_DOT_DASH:              UnderlineType.DOT_DOT_DASH,
    WD_UNDERLINE.WAVY:                      UnderlineType.WAVY,
    WD_UNDERLINE.WAVY_DOUBLE:               UnderlineType.WAVY_DOUBLE,
    WD_UNDERLINE.THICK:                     UnderlineType.THICK,
    WD_UNDERLINE.DOTTED_HEAVY:              UnderlineType.DOTTED_HEAVY,
    WD_UNDERLINE.DASH_HEAVY:                UnderlineType.DASH_HEAVY,
    WD_UNDERLINE.DASH_LONG_HEAVY:           UnderlineType.DASH_LONG_HEAVY,
    WD_UNDERLINE.DOT_DASH_HEAVY:            UnderlineType.DOT_DASH_HEAVY,
    WD_UNDERLINE.DOT_DOT_DASH_HEAVY:        UnderlineType.DOT_DOT_DASH_HEAVY,
    WD_UNDERLINE.WAVY_HEAVY:                UnderlineType.WAVY_HEAVY
})


WD_LINE_STYLE_MAP = Dict({
    "nil":                                  BorderPattern.NONE,
    "single":                               BorderPattern.SINGLE,
    "dotted":                               BorderPattern.DOTTED,
    "dashSmallGap":                         BorderPattern.DASHED,
    "dashed":                               BorderPattern.LONG_DASHED,
    "dotDash":                              BorderPattern.DOT_DASH,
    "dotDotDash":                           BorderPattern.DOT_DOT_DASH,
    "double":                               BorderPattern.DOUBLE,
    "triple":                               BorderPattern.TRIPLE,
    "thinThickSmallGap":                    BorderPattern.THIN_THICK_SMALL_GAP,
    "thickThinSmallGap":                    BorderPattern.REVERSED_THIN_THICK_SMALL_GAP,
    "thinThickThinSmallGap":                BorderPattern.THIN_THICK_THIN_SMALL_GAP,
    "thinThickMediumGap":                   BorderPattern.THIN_THICK_MEDIUM_GAP,
    "thickThinMediumGap":                   BorderPattern.REVERSED_THIN_THICK_MEDIUM_GAP,
    "thinThickThinMediumGap":               BorderPattern.THIN_THICK_THIN_MEDIUM_GAP,
    "thinThickLargeGap":                    BorderPattern.THIN_THICK_LARGE_GAP,
    "thickThinLargeGap":                    BorderPattern.REVERSED_THIN_THICK_LARGE_GAP,
    "thinThickThinLargeGap":                BorderPattern.THIN_THICK_THIN_LARGE_GAP,
    "wave":                                 BorderPattern.WAVE,
    "doubleWave":                           BorderPattern.DOUBLE_WAVE,
    "dashDotStroked":                       BorderPattern.DASH_DOT_STROKED,
    "threeDEmboss":                         BorderPattern.THREE_D_EMBOSS,
    "threeDEngrave":                        BorderPattern.THREE_D_ENGRAVE,
    "outset":                               BorderPattern.OUTSET,
    "inset":                                BorderPattern.INSET
})