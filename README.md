# metadata+ exhibit site

Edit `content.md`, then run `python3 build.py` to regenerate `index.html`.
Photos go in `assets/photos/` with the file names the page asks for. A same-named `.webp` is served instead of the `.jpg`/`.png`, so after replacing a photo, remake it (`cwebp -q 80 -m 6 -sharp_yuv name.jpg -o name.webp`) or delete it.

## License

The code is MIT. The writing, photographs and video are (c) 2026 John Park, all rights reserved. Inter, Courier Prime and Source Serif 4 load from Google Fonts under the SIL Open Font License 1.1.
