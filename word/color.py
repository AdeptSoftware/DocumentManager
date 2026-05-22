# color.py


class Color:
    def __init__(self, r: int, g: int, b: int, a: int = 255):
        self.r = r
        self.g = g
        self.b = b
        self.a = a

    def __str__(self):
        return f"{self.r:02X}{self.g:02X}{self.b:02X}"

    def __int__(self):
        return (self.a << 24) | (self.r << 16) | (self.g << 8) | self.b

    def as3Component(self):
        return self.r, self.g, self.b

    def toBGR(self):
        return (self.b << 16) | (self.g << 8) | self.r

    @staticmethod
    def fromARGB(clr: int) -> "Color":
        if clr is not None:
            return Color((clr >> 16) & 0xFF, (clr >> 8) & 0xFF, clr & 0xFF, (clr >> 24) & 0xFF)
        return None

    @staticmethod
    def fromBGR(clr: int) -> "Color":
        clr = clr & 0xFFFFFFFF
        return Color(clr & 0xFF, (clr >> 8) & 0xFF, (clr >> 16) & 0xFF, 255)

    @staticmethod
    def fromHex(hex_string: str, default_alpha=255) -> "Color":
        if hex_string:
            length = len(hex_string)
            if length >= 6:
                r = int(hex_string[0:2], 16)
                g = int(hex_string[2:4], 16)
                b = int(hex_string[4:6], 16)
                a = int(hex_string[6:8], 16) if length >= 8 else default_alpha
                return Color(r, g, b, a)
        return None