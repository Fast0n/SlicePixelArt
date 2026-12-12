"""Divide un'immagine (pixel art) in N tessere della stessa dimensione."""

import argparse
import math
import shutil
from pathlib import Path

from PIL import Image


def grid_size(number_tiles):
    """Colonne e righe della griglia (stesso calcolo di image_slicer)."""
    columns = math.ceil(math.sqrt(number_tiles))
    rows = math.ceil(number_tiles / columns)
    return columns, rows


def slice_image(source, number_tiles, output_dir):
    with Image.open(source) as image:
        width, height = image.size
        columns, rows = grid_size(number_tiles)
        tile_w, tile_h = width // columns, height // rows

        tiles = []
        for row in range(rows):
            for col in range(columns):
                box = (col * tile_w, row * tile_h,
                       (col + 1) * tile_w, (row + 1) * tile_h)
                name = output_dir / f"{source.stem}_{row + 1:02d}_{col + 1:02d}.png"
                image.crop(box).save(name)
                tiles.append(name)
    return tiles


def main():
    parser = argparse.ArgumentParser(description="Slice a pixel art into N tiles")
    parser.add_argument("png_file", type=Path, help="image to slice")
    parser.add_argument("number_to_slice", type=int, help="number of tiles (2-99)")
    args = parser.parse_args()

    if not args.png_file.is_file():
        parser.error(f"file not found: {args.png_file}")
    if not 2 <= args.number_to_slice <= 99:
        parser.error("number_to_slice must be between 2 and 99")

    # Cartella con il nome del file; l'originale viene copiato in raw/ (non più spostato)
    output_dir = Path(args.png_file.stem)
    (output_dir / "raw").mkdir(parents=True, exist_ok=True)
    shutil.copy2(args.png_file, output_dir / "raw" / args.png_file.name)

    tiles = slice_image(args.png_file, args.number_to_slice, output_dir)
    print(f"{len(tiles)} tiles saved in {output_dir}/")


if __name__ == "__main__":
    main()
