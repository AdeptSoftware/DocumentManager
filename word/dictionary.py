# dictionary.py


class Dict(dict):
    def key(self, value):
        for key in self:
            if self[key] == value:
                return key
        raise ValueError(f"Unknown value {value} in dict!")