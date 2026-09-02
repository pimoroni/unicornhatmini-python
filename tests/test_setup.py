from unittest import mock


def test_setup(spidev):
    from unicornhatmini import UnicornHATMini
    unicornhatmini = UnicornHATMini()

    spidev.SpiDev.assert_has_calls((
        mock.call(0, 0),
        mock.call(0, 1)
    ), any_order=True)

    del unicornhatmini


def test_chip_select_left_to_spidev(spidev):
    from unicornhatmini import UnicornHATMini
    unicornhatmini = UnicornHATMini()

    for device, _, _ in (unicornhatmini.left_matrix, unicornhatmini.right_matrix):
        assert device.no_cs is False


def test_shutdown(spidev, atexit):
    from unicornhatmini import UnicornHATMini
    unicornhatmini = UnicornHATMini()

    atexit.register.assert_called_once_with(unicornhatmini._exit)
    unicornhatmini._exit()
