import pytest
from television import Television


def test_init_defaults():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_power_on_off():
    tv = Television()
    tv.power()
    assert "Power = True" in str(tv)
    tv.power()
    assert "Power = False" in str(tv)


def test_mute_does_not_change_volume_on_and_off():
    tv = Television()
    tv.power()
    tv.volume_up()
    before = str(tv)
    tv.mute()
    assert str(tv) == before
    tv.mute()
    assert str(tv) == before

    tv2 = Television()
    before2 = str(tv2)
    tv2.mute()
    assert str(tv2) == before2
    tv2.mute()
    assert str(tv2) == before2


def test_channel_up_off_no_change():
    tv = Television()
    tv.channel_up()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_channel_up_on_and_wrap():
    tv = Television()
    tv.power()
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"
    tv.channel_up()
    assert "Channel = 1" in str(tv)
    tv.channel_up()
    assert "Channel = 2" in str(tv)
    tv.channel_up()
    assert "Channel = 3" in str(tv)
    tv.channel_up()
    assert "Channel = 0" in str(tv)


def test_channel_down_off_no_change():
    tv = Television()
    tv.channel_down()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_channel_down_on_and_wrap():
    tv = Television()
    tv.power()
    tv.channel_down()
    assert "Channel = 3" in str(tv)
    tv.channel_down()
    assert "Channel = 2" in str(tv)


def test_volume_up_off_no_change():
    tv = Television()
    tv.volume_up()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_volume_up_on_and_max_clamp():
    tv = Television()
    tv.power()
    tv.volume_up()
    assert "Volume = 1" in str(tv)
    tv.volume_up()
    assert "Volume = 2" in str(tv)
    tv.volume_up()
    assert "Volume = 2" in str(tv)


def test_volume_up_muted_unmutes_and_changes():
    tv = Television()
    tv.power()
    tv.mute()
    tv.volume_up()
    assert "Volume = 1" in str(tv)
    tv.volume_up()
    assert "Volume = 2" in str(tv)


def test_volume_down_off_no_change():
    tv = Television()
    tv.volume_down()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"


def test_volume_down_on_and_min_clamp():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    assert "Volume = 2" in str(tv)
    tv.volume_down()
    assert "Volume = 1" in str(tv)
    tv.volume_down()
    assert "Volume = 0" in str(tv)
    tv.volume_down()
    assert "Volume = 0" in str(tv)


def test_volume_down_muted_unmutes_and_decreases():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    assert "Volume = 2" in str(tv)
    tv.mute()
    tv.volume_down()
    assert "Volume = 1" in str(tv)
