# utils.py


def init_struct(_type, _data):
    return _type() if _data is None else _data


def update_checkable_button(_button, _type, _data):
    result = _data.compare(_type())
    _button.setChecked(not result)