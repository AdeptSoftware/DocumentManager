# data_manager.py
from formatting.structures import FormattingFile
from pathlib                        import Path
from copy                           import deepcopy
import json


class FormattingManager:
    """ Класс, управляющий состоянием json-объекта с правилами форматирования """
    def __init__(self, filename: str):
        self._output_file       = Path(filename)
        self._original_data     = {}
        self._modified_data     = {}

        if self._output_file.exists():
            self._original_data = json.loads(self._output_file.read_text())
            self._modified_data = deepcopy(self._original_data)
        else:
            raise FileExistsError(f"File not found:\n{filename}")

    def accept(self):
        """ Сохранение изменений """
        self._original_data     = deepcopy(self._modified_data)
        self._output_file.write_text(json.dumps(self._original_data))

    def decline(self):
        """ Откат изменений """
        self._modified_data     = deepcopy(self._original_data)

    def is_modified(self):
        return self._original_data != self._modified_data

    @property
    def path(self) -> str:
        return str(self._output_file)

    @property
    def data(self) -> FormattingFile:
        return FormattingFile(self._modified_data)