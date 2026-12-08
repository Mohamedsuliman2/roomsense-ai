# Slides

- `RoomSense_AI_Final_Presentation.pptx` — editable deck (15 slides, speaker notes on every slide)
- `RoomSense_AI_Final_Presentation.pdf` — review copy
- `build_slides.js` — optional generator; every number is read from `results/key_numbers.json`, so the slides cannot drift from the results.

To rebuild (needs Node.js): `npm install pptxgenjs react react-dom react-icons sharp`, then `node slides/build_slides.js`. The professor does not need this; the .pptx is committed.

Room drawings are conceptual illustrations, not photographs. Slide 13 uses a real (cropped) screenshot of `demo/app.py` running.
