from serpens.chapter.chapter5 import Coordinate, Coordinate3


def test_coordinate_stores_lat_and_lon():
    c = Coordinate(10.5, -20.25)

    assert (c.lat, c.lon) == (10.5, -20.25)


def test_coordinate3_is_a_named_tuple():
    c = Coordinate3(35.689, 139.691)

    assert c == (35.689, 139.691)
    assert c.lat == 35.689
    assert c.lon == 139.691


def test_coordinate3_str_north_east():
    assert str(Coordinate3(35.689, 139.691)) == "35.7°N, 139.7°E"


def test_coordinate3_str_south_west():
    assert str(Coordinate3(-23.547778, -46.635833)) == "23.5°S, 46.6°W"


def test_coordinate3_str_zero_is_north_east():
    assert str(Coordinate3(0, 0)) == "0.0°N, 0.0°E"


def test_coordinate3_repr_is_unchanged_tuple_repr():
    assert repr(Coordinate3(1.0, 2.0)) == "Coordinate3(lat=1.0, lon=2.0)"
