# Unicorn HAT Mini

[![Tests](https://img.shields.io/github/actions/workflow/status/pimoroni/unicornhatmini-python/test.yml?branch=master&label=tests)](https://github.com/pimoroni/unicornhatmini-python/actions/workflows/test.yml)
[![Coverage Status](https://coveralls.io/repos/github/pimoroni/unicornhatmini-python/badge.svg?branch=master)](https://coveralls.io/github/pimoroni/unicornhatmini-python?branch=master)
[![PyPi Package](https://img.shields.io/pypi/v/unicornhatmini.svg)](https://pypi.python.org/pypi/unicornhatmini)
[![Python Versions](https://img.shields.io/pypi/pyversions/unicornhatmini.svg)](https://pypi.python.org/pypi/unicornhatmini)

A 17x7 RGB LED matrix and four buttons, driven over SPI by a pair of Holtek HT16D35 controllers.

# Requirements

You must enable SPI on your Raspberry Pi:

* Run `sudo raspi-config nonint do_spi 0`

The installer below does this for you.

# Installing

Stable library from PyPi:

* Just run `pip3 install unicornhatmini`

Latest/development library from GitHub:

* `git clone https://github.com/pimoroni/unicornhatmini-python`
* `cd unicornhatmini-python`
* `./install.sh --unstable`

The installer sets up a virtual environment in `~/.virtualenvs/pimoroni` and copies the examples to `~/Pimoroni/unicornhatmini/`.

# Usage

```python
from unicornhatmini import UnicornHATMini

unicornhatmini = UnicornHATMini()
unicornhatmini.set_brightness(0.1)
unicornhatmini.set_pixel(0, 0, 255, 0, 0)
unicornhatmini.show()
```

See [REFERENCE.md](REFERENCE.md) for the full function reference, and [examples/](examples/) for working code.
