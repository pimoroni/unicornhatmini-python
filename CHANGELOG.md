0.1.0
-----

* Chip select is now left to spidev, which fixes the display on Bookworm and later
* Dropped the RPi.GPIO dependency; the library no longer touches GPIO directly
* Repackaged to pyproject.toml/hatch, library/ flattened to repo root
* Version now derived from the git tag, `__version__` from package metadata
* Dropped the module-level `__main__` demo, the examples cover it
* Python 3.9 or later, Python 2 support dropped

0.0.2
-----

* Fix for Pi kernel 5.4.51, removed cshigh setting from SPI setup

0.0.1
-----

* Initial Release
