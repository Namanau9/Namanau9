# Codebound print kit

The recurring mark is AU–09, an orange visor and three slanted strokes. The character is fictional. The printed cover and nine original illustrations live in [docs/art](docs/art). Prints 1–7 follow campaign order, 8 is the portrait and 9 closes the story.

| Ink | Role |
|---|---|
| Carbon #111111 | Ground, outlines and text |
| Concrete #E8E6DF | Paper and reading surfaces |
| Acid #E5FF00 | Player, focus and recovered signals |
| Signal #FF5722 | Movement and encounter emphasis |
| Violet #9D4EDD | Neural districts and activity |
| Grey #777777 | Grid and transit lines |

Keep critical facts in Markdown. Only the boot strip changes ink for the reader's theme. The remaining plates have opaque grounds. The map uses a 1000 × 560 grid with station origins shared by SVG and HTML. The mobile view places the district record beneath the map. All districts are buttons with keyboard equivalents.

Edit [art.py](scripts/art.py) for shapes and coordinates. The skyline uses a fixed seed so rebuilding a profile never changes its geography. Use simple SVG paths, pixel sprites and monospace labels. Keep animation optional and preserve a readable static frame.
