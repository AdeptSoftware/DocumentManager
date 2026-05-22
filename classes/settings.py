# settings.py
from classes.json_struct    import JsonStructProxy, json_struct
from pathlib                import Path
import json


@json_struct
class SettingFormatting(JsonStructProxy):
    last_fmt_filename:      str
    last_document:          str
    last_style_filename:    str
    expert_mode:            bool


@json_struct
class SettingFile(JsonStructProxy):
    formatting:         SettingFormatting = None

# ======== ========= ========= ========= ========= ========= ========= =========

class Settings(SettingFile):
    """ Класс файла с настройками приложения """
    def __init__(self, filename="settings.json"):
        self._path = Path(filename)
        super().__init__(json.loads(self._path.read_text()) if self._path.exists() else dict())

        if self.formatting is None:
            self.formatting = SettingFormatting()

    def __del__(self):
        dump = json.dumps(self.json())
        obj  =  self._path.read_text() if self._path.exists() else None
        if dump != obj:
            self._path.write_text(dump)