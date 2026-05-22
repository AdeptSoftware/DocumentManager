# shading.py
from word.abstract.shading  import AbstractShading
from word.enums             import ShadingPattern
from word.lib_docx.element  import Element
from word.color import Color


class Shading(AbstractShading, Element):
    def __init__(self, obj, styles):
        super().__init__(obj, styles)
        self._pattern   = self._styles.table_shading.pattern                                                            # type: ShadingPattern
        self._color     = self._styles.table_shading.color                                                              # type: int
        self._read()

    @property
    def color(self) -> int:
        return self._color

    @property
    def pattern(self) -> ShadingPattern:
        return self._pattern

    def _read(self):
        shading = self._find(self._element.tcPr, ["w:shd"], "w:val", "w:color", "w:fill")
        if shading is not None:
            if shading[0] == "clear" and shading[1] == "auto" and shading[2] != "auto":
                shading[1], shading[2] = shading[2], shading[1]
            self._color   = int(Color.fromHex(shading[1])) if shading[1] != "auto" else self._styles.table_shading.color
            self._pattern = self.string2pattern(shading[0])

    @staticmethod
    def string2pattern(string) -> ShadingPattern:
        match string:
            case None:                      return self._styles.table_shading.pattern
            case "clear":                   return ShadingPattern.CLEAR
            case "solid":                   return ShadingPattern.SOLID
            case "pct5":                    return ShadingPattern.TRANSPARENT_5
            case "pct10":                   return ShadingPattern.TRANSPARENT_10
            case "pct12":                   return ShadingPattern.TRANSPARENT_12
            case "pct15":                   return ShadingPattern.TRANSPARENT_15
            case "pct20":                   return ShadingPattern.TRANSPARENT_20
            case "pct25":                   return ShadingPattern.TRANSPARENT_25
            case "pct30":                   return ShadingPattern.TRANSPARENT_30
            case "pct35":                   return ShadingPattern.TRANSPARENT_35
            case "pct37":                   return ShadingPattern.TRANSPARENT_37
            case "pct40":                   return ShadingPattern.TRANSPARENT_40
            case "pct45":                   return ShadingPattern.TRANSPARENT_45
            case "pct50":                   return ShadingPattern.TRANSPARENT_50
            case "pct55":                   return ShadingPattern.TRANSPARENT_55
            case "pct60":                   return ShadingPattern.TRANSPARENT_60
            case "pct62":                   return ShadingPattern.TRANSPARENT_62
            case "pct65":                   return ShadingPattern.TRANSPARENT_65
            case "pct70":                   return ShadingPattern.TRANSPARENT_70
            case "pct75":                   return ShadingPattern.TRANSPARENT_75
            case "pct80":                   return ShadingPattern.TRANSPARENT_80
            case "pct85":                   return ShadingPattern.TRANSPARENT_85
            case "pct87":                   return ShadingPattern.TRANSPARENT_87
            case "pct90":                   return ShadingPattern.TRANSPARENT_90
            case "pct95":                   return ShadingPattern.TRANSPARENT_95
            case "horzStripe":              return ShadingPattern.DARK_HORIZONTAL
            case "vertStripe":              return ShadingPattern.DARK_VERTICAL
            case "reverseDiagStripe":       return ShadingPattern.DARK_DIAGONAL_DOWN
            case "diagStripe":              return ShadingPattern.DARK_DIAGONAL_UP
            case "horzCross":               return ShadingPattern.DARK_GRID
            case "diagCross":               return ShadingPattern.DARK_TRELLIS
            case "thinHorzStripe":          return ShadingPattern.LIGHT_HORIZONTAL
            case "thinVertStripe":          return ShadingPattern.LIGHT_VERTICAL
            case "thinReverseDiagStripe":   return ShadingPattern.LIGHT_DIAGONAL_DOWN
            case "thinDiagStripe":          return ShadingPattern.LIGHT_DIAGONAL_UP
            case "thinHorzCross":           return ShadingPattern.LIGHT_GRID
            case "thinDiagCross":           return ShadingPattern.LIGHT_TRELLIS
            case _:
                raise ValueError(f"Unsupported shading pattern: {string}!")
