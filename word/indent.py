# indent.py


def get_display_left_indent(special_indent, program_value) -> float:
    # LeftIndent зависит от FirstLineIndent. Поэтому для вывода значения из приложения его необходимо вычислить
    # Он всегда является отрицательным значением FirstLineIndent, если FirstLineIndent < 0.0
    if special_indent < 0.0:    # display_value = program_value + FirstLineIndent
        return program_value + special_indent
    return program_value        # если >= 0.0, то program_value = display_value

def get_program_left_indent(special_indent, converted_display_value):
    if special_indent < 0.0:    # program_value = displayed_value - FirstLineIndent
        return converted_display_value - special_indent
    return converted_display_value

def recalc_program_left_indent(program_left_indent, old_special_indent, new_special_intend):
    if old_special_indent < 0.0:
        program_left_indent += old_special_indent  # конвертация в display_value
    if new_special_intend < 0.0:
        program_left_indent -= new_special_intend  # конвертация в program_value
    return program_left_indent