# SlicePixelArt

[![Donate](https://img.shields.io/badge/Donate-PayPal-blue?style=flat-square)](https://paypal.me/fast0n)


This is a Python script to slice a pixel art into N tiles of the same size.

![Slice result](img/sample.png)

## Install
```
pip install -r requirements.txt
```

## How to use

```
python3 slice.py <PNG_file> <number_to_slice>
```

The tiles are saved in a folder with the same name as the image (e.g. `art/art_01_01.png`), with a copy of the original in `art/raw/`. The original file is no longer moved.
