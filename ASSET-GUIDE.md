# GitHub Profile Kit

A dark graphite / deep-blue and icy-blue visual system for the `tejasmahajan-git` GitHub profile.

## Files
- `README.md` — profile layout and project links.
- `assets/banner.svg` — profile hero.
- `assets/header-*.svg` — section headers.
- `assets/cards/` — ten project cards.
- `assets/pillars.svg`, `assets/tech-strip.svg` — skills and methods.
- `assets/sigils/` — twelve standalone icy-blue emblem SVGs, transparent background.
- `assets/divider.svg`, `assets/footer.svg` — layout details.

## Use
1. Copy the contents of this folder into the root of the GitHub profile repository.
2. Keep the `assets/` folder structure intact.
3. Use `README.md` as the repository profile README.
4. Preview the README on GitHub after pushing. GitHub may cache externally hosted statistics cards.

All local SVGs are standalone vector files with transparent backgrounds where appropriate. The SVG assets use no external fonts, raster images, scripts, or linked resources.

## Rebuild / validate
```bash
python build_assets.py
```

The build script validates the SVG assets. Edit SVG source files directly to customize shapes, colors, or text.

## Color palette
- Near-black: `#08090D`
- Deep blue: `#173B73`
- Ice blue: `#9FE8FF`
- Midnight blue: `#071A35`

The black / graphite foundation is retained; blue accents have been replaced with a deep-blue and icy-blue system.
