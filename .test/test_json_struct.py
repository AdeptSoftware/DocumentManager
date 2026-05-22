from classes.json_struct import json_struct, JsonStructProxy, JsonTypedListProxy
import pytest


@json_struct
class TestStruct(JsonStructProxy):
    i: int
    f: float
    d: dict
    l: object
    s: str


@json_struct
class TestInitStruct(JsonStructProxy):
    i: int      = 1
    f: float    = 1.5
    d: dict     = None
    l: object   = None
    s: str      = "text"


@json_struct
class TestItemsStruct(JsonStructProxy):
    l: JsonTypedListProxy[TestInitStruct]
    v: int


@json_struct
class TestNoneItemsStruct(JsonStructProxy):
    l: JsonTypedListProxy[TestInitStruct] = None


def test_common_struct():
    TestStruct()

def test_init_common_struct():
    TestInitStruct()

def test_wrong_init_struct():
    @json_struct
    class TestWrongInitStruct(JsonStructProxy):
        i: int = 1.5

    TestWrongInitStruct()

def test_wrong_init_type():
    with pytest.raises(TypeError):
        TestInitStruct({"i": 15.0})

def test_wrong_list_struct():
    with pytest.raises(TypeError):
        @json_struct
        class TestListStruct(JsonStructProxy):
            l: list

        TestListStruct()

def test_wrong_init_list_struct():
    with pytest.raises(ValueError):
        @json_struct
        class TestInitListStruct(JsonStructProxy):
            l: list     = []

        TestInitListStruct()

def test_wrong_init_none_list_struct():
    with pytest.raises(TypeError):
        @json_struct
        class TestInitNoneListStruct(JsonStructProxy):
            l: list     = None

        TestInitNoneListStruct()

def test_init_none_items_struct():
    instance = TestNoneItemsStruct()
    assert instance.l is None
    instance.l = JsonTypedListProxy(TestInitStruct, [])

def test_wrong_init_struct_with_empty_list():
    with pytest.raises(TypeError):
        @json_struct
        class TestListStruct(JsonStructProxy):
            l: JsonTypedListProxy[TestInitStruct] = JsonTypedListProxy(TestInitStruct, [])

        TestListStruct()

def test_wrong_init_struct_with_items():
    with pytest.raises(TypeError):
        @json_struct
        class TestListStruct(JsonStructProxy):
            l: JsonTypedListProxy[TestInitStruct] = JsonTypedListProxy(TestInitStruct, [ TestInitStruct() ])

        TestListStruct()

def test_nested_struct():
    @json_struct
    class TestNestedStruct(JsonStructProxy):
        data: TestInitStruct

    instance = TestNestedStruct()
    instance.data = TestInitStruct()
    instance.data.i = 70

    with pytest.raises(ValueError):
        @json_struct
        class TestNestedStruct2(JsonStructProxy):
            data: TestInitStruct = TestInitStruct()

        TestNestedStruct2()

def test_init_items_struct():
    instance = TestNoneItemsStruct()
    assert instance.l is None

    with pytest.raises(ValueError):
        instance.l = JsonTypedListProxy(TestInitStruct, [ 2 ])
    with pytest.raises(ValueError):
        instance.l = JsonTypedListProxy(TestInitStruct, [ None ])
    with pytest.raises(ValueError):
        instance.l = JsonTypedListProxy(TestInitStruct, [ 2, None, "x" ])
    instance.l = JsonTypedListProxy(TestInitStruct, [ TestInitStruct() ])

def test_wrong_init_none_items_struct():
    instance = TestNoneItemsStruct()
    assert instance.l is None
    with pytest.raises(TypeError):
        instance.l = JsonTypedListProxy(TestStruct, [])

def test_methods():
    instance = TestItemsStruct()
    instance.l.create({"i": 50})
    instance.l.create({"f": 75.0})
    instance.l.create()
    instance.v = 45

    assert instance.json()["l"][0]["i"] == 50
    assert instance.l[1].f == 75.0

    instance.l.swap(0, 1)
    assert instance.l[0].f == 75.0 and instance.l[1].i == 50

    for item in instance.l:
        assert item.i is not None

    instance.l.delete(0)
    assert len(instance.l) == 2

def test_wrong_assigning():
    instance = TestStruct()
    with pytest.raises(TypeError):
        instance.i = []

def test_wrong_assigning_2():
    instance = TestStruct()
    with pytest.raises(TypeError):
        instance.i = 50.0

def test_update():
    first  = TestInitStruct({"i": 40, "f": 5.0, "s": "title"})
    second = TestInitStruct({"i": 60, "f": 8.0, "s": "name"})
    first.update(second)
    second.f = 9.0
    assert first.i  == 60 and first.f  == 8.0 and first.s  == "name"
    assert second.i == 60 and second.f == 9.0 and second.s == "name"

from formatting.structures import *
def test_logic():
    @json_struct
    class SomeJsonStruct(JsonStructProxy):
        name: str = "text"
        data: dict = None
        values: JsonTypedListProxy[FormattingTableRect]  # МОЖНО ИСПОЛЬЗОВАТЬ ТОЛЬКО СПИСОК СТРУКТУР

    data = {"data": {"1": 2}, "name": "ok"}
    example1 = SomeJsonStruct(data)
    example2 = example1.copy()
    example2.name = "OK"
    assert example2.name == "OK" and example1.name == "ok"

    json_data = {}

    file = FormattingFile(json_data)
    item1 = file.items.create({"name": "1"})
    item2 = file.items.create({"name": "2"})
    item3 = file.items.create({"name": "3"})

    file.items.swap(0, 2)
    assert file.items[2].name == "1" and file.items[0].name == "3"
    assert item1.name == "1" and item3.name == "3"

    json_data["items"][0]["name"] = "xxx"
    assert item3.name == "xxx"

    item                        = item2
    item.name                   = "My item"
    item.type                   = FormattingItemType.TABLE
    item.table                  = FormattingTable()
    item.table.table_parameters = FormattingTableParameters()

    item.table.table_parameters.interval = 45.0
    assert json_data["items"][1]["table"]["table_parameters"]["intervals"] == 45
    assert item.type == FormattingItemType.TABLE

    print(json_data)