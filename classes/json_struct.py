# json_struct.py - здесь код для создания из json-объекта связанных структур
from dataclasses    import dataclass, fields, MISSING
from typing         import Dict, Any, Type, TypeVar, List, Iterator, Generic, get_args, get_origin
from copy           import deepcopy
from enum           import Enum

""" # Пример использования
@json_struct                                            # Продвинутый аналог dataclass
class SomeJsonStruct(JsonStructProxy):
    name:   str     = "text"                            # НЕ МЕНЯЙТЕ ТИП ОБЪЕКТА В ПРОЦЕССЕ ВЫПОЛНЕНИЯ
    info:   dict    = None                              # Если установили None, то не забудьте инициализировать
#   items:  list                                        # НЕ ИСПОЛЬЗОВАТЬ list и его производные классы!
    values: JsonTypedListProxy[OtherJsonStruct]         # МОЖНО ИСПОЛЬЗОВАТЬ ТОЛЬКО СПИСОК СТРУКТУР
    data:   OtherSomeJsonStruct                         # JsonTypedListProxy, OtherSomeJsonStruct НЕ ПРИСВАИВАТЬ
                                                        # значения в объявлении класса!
    
example1 = SomeJsonStruct()
example2 = SomeJsonStruct({"name": ""})
"""


_T = TypeVar("_T", bound="JsonStructProxy")
class JsonTypedListProxy(Generic[_T]):
    """ Заменяет работу со списками dataclass-структур """
    def __init__(self, cls: Type[_T], data: List[Any] = None):
        assert data is None or isinstance(data, list)
        data = data if data is not None else list()

        if data:
            # Проверим, что список состоит из объектов одного типа
            if all(isinstance(item, cls) for item in data):
                for index, item in enumerate(data):
                    data[index] = item.json()
            elif not all(isinstance(item, dict) for item in data):
                raise ValueError(f"JsonTypedListProxy({cls.__name__}, <unknown data: {str(data)}>)")

        self._list = data
        self._type = cls

    def __iter__(self) -> Iterator[_T]:
        for item in self._list:
            yield self._type(item)

    def __getitem__(self, index) -> _T:
        return self._type(self._list[index])

    def __len__(self) -> int:
        return len(self._list)

    def create(self, *args, **kwargs) -> _T:
        instance = self._type(*args, **kwargs)
        self._list.append(instance._data_)                                                                              # noqa
        return instance

    def remove(self, item: _T):
        for index, obj in enumerate(self._list):
            if obj is item._data_:                                                                                      # noqa
                self._list.pop(index)
                return
        raise ValueError(f"The object has already been deleted:\n{str(item)}")

    def delete(self, index: int):
        self._list.pop(index)

    def swap(self, index1, index2):
        self._list[index1], self._list[index2] = self._list[index2], self._list[index1]

    def append(self, items: List):
        for args in items:
            self.create(*args)

    def clear(self):
        self._list.clear()


@dataclass
class JsonStructProxy:
    """ Заменяет работу со словарем на dataclass-структуры """
    def __init__(self, data: Dict[str, Any] = None):
        assert data is None or isinstance(data, dict)
        self._data_ = data if data is not None else {}

        # Заполним отсутствующие поля в инициализирующем словаре значениями по умолчанию
        for field in fields(self):
            if field.name not in self._data_:
                origin = get_origin(field.type)
                if field.default == MISSING:
                    # Нельзя использовать обычные списки, так как нет контроля за добавлением/удалением элементов
                    assert origin != list
                    if origin == JsonTypedListProxy:
                        self._data_[field.name] = []
                    else:
                        self._data_[field.name] = None
                elif field.default is not None and origin == JsonTypedListProxy:
                    raise TypeError(f"The {self.__class__.__name__}.{field.name} = {field.default} unsupported action!")
                else:
                    self._data_[field.name] = field.default
            else:
                data_type = type(data[field.name])
                if data[field.name] is not None and data_type != field.type:
                    if data_type == list:
                        if get_origin(field.type) == JsonTypedListProxy:
                            continue
                    elif data_type == dict:
                        if issubclass(field.type, JsonStructProxy):
                            continue
                    elif issubclass(field.type, Enum):
                        value = data[field.name]
                        if not issubclass(type(value), Enum):
                            data[field.name] = field.type(value)
                        continue
                    name = self.__class__.__name__
                    raise TypeError(f"The {name}.{field.name} expects {field.type}, but receives {data_type}")

    def copy(self):
        return self.__class__(deepcopy(self._data_))

    def json(self) -> dict:
        return deepcopy(self._data_)

    def update(self, other: "JsonStructProxy"):
        self._data_.update(other._data_)

    def compare(self, other: "JsonStructProxy", equal=True):
        if equal:
            return self._data_ == other._data_
        else: # Проверка на то, что все поля изменены
            for key, value in self._data_.items():
                if other._data_[key] == value:
                    return False
            return True


class _JsonStructFieldDescriptor:
    """ Дескриптор, управляющий доступом к полям dataclass-структуры """
    def __init__(self, name: str, field_type: Type):
        self._type = field_type
        self._name = name

    def __get__(self, instance: JsonStructProxy, owner=None):
        if instance is None:
            return self

        value = instance._data_.get(self._name)                                                                         # noqa
        if value is None:
            return None

        # Для списков (без этого json-объект содержит структуры, которые не преобразуются в json-строку)
        if isinstance(value, list):
            item_types = get_args(self._type)
            assert len(item_types) == 1
            return self._type(item_types[0], value)
        # Для преобразования в enum-тип
        if issubclass(self._type, Enum):
            return value
        # Для структур, унаследованных от JsonStructProxy
        if isinstance(self._type, type) and issubclass(self._type, JsonStructProxy):
            proxy = self._type(value)
            # Записываем в наш json-объект из другой родственной структуры
            instance._data_[self._name] = proxy._data_                                                                  # noqa
            return proxy
        return value

    def __set__(self, instance: JsonStructProxy, value):
        if self._type != type(value):
            if value is None:
                pass
            elif not isinstance(value, JsonTypedListProxy):
                name = instance.__class__.__name__
                raise TypeError(f"The <class '{name}'>.{self._name} expects {self._type}, but receives {type(value)}")
            elif get_args(self._type)[0] != value._type:                                                                # noqa
                name = instance.__class__.__name__
                class_type = f"{type(value)}[{value._type}]"                                                            # noqa
                raise TypeError(f"The <class '{name}'>.{self._name} expects {self._type}, but receives {class_type}")
            else:
                value = [ item.json() for item in value ]
        elif not isinstance(value, list):
            if isinstance(value, JsonStructProxy):
                value = value._data_                                                                                    # noqa
            elif issubclass(self._type, Enum):
                pass # value = value.value
        instance._data_[self._name] = value                                                                             # noqa


def json_struct(cls: Type[_T]) -> Type[_T]:
    """ Декоратор для dataclass-структур """
    def __init__(self, data=None):
        JsonStructProxy.__init__(self, data)

    cls = dataclass(init=False)(cls)

    # Для своих реализаций __init__
    if cls.__init__ is JsonStructProxy.__init__:
        cls.__init__ = __init__

    for field in fields(cls):
        # Нельзя использовать обычные списки, так как нет контроля за добавлением/удалением элементов
        if field.type == list: # обрабатывает не все случаи (например, не смотрит на наследование)
            raise TypeError(f"{field.type} is an unsupported type! Please use JsonTypedListProxy instead of lists")
        if not field.name.startswith('_'):
            setattr(cls, field.name, _JsonStructFieldDescriptor(field.name, field.type))
    return cls