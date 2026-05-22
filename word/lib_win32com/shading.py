# shading.py
from word.enums                     import ShadingPattern
from word.abstract.shading          import AbstractShading
from word.lib_win32com.constants    import WD_TEXTURE_INDEX_MAP
from word.color                     import Color


class Shading(AbstractShading):
    def __init__(self, obj):
        self._object = obj

    @property
    def color(self) -> int:
        if not self._object.Shading.Texture: # clear
            return int(Color.fromBGR(self._object.Shading.BackgroundPatternColor))
        return int(Color.fromBGR(self._object.Shading.ForegroundPatternColor))

    @property
    def pattern(self) -> ShadingPattern:
        return WD_TEXTURE_INDEX_MAP.get(self._object.Shading.Texture)

