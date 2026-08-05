# qrez

High-rate screen-to-camera data transfer via streaming visual codes.

qrez turns a screen and a camera into a one-way data link: files are encoded
into a temporal stream of visual codes, played on any display, and decoded
from camera capture on the receiving device. No network, no pairing, no
radio. The design targets the gap documented in `research/landscape.md`:
published smartphone-receiver systems have been stuck near 1 Mbps since
2010 while camera hardware has improved by more than an order of magnitude.

## Status

Pre-alpha scaffold. The package name is reserved while the core is built.
Nothing here is a stable API yet.

## Design directions (research-backed, see research/landscape.md)

- Rateless (fountain-coded) transport, so any sufficient subset of frames
  reconstructs the file: no synchronization, no retransmission path needed.
- Layered colour multiplexing: more than one payload plane per displayed
  frame, with a learned demixer at the receiver.
- Transitional-frame recovery instead of transitional-frame discard.
- Raw sensor (CFA) decoding as the long-range receiver direction.

## Development

```powershell
pip install -e ".[dev]"
pytest tests/ -v
```

## Research context

`research/landscape.md` contains the full literature landscape: 24 systems,
tools, and standards compared; channel impairment inventory; gap analysis;
and the publication assessment this project follows.

## License

MIT. Copyright (c) 2026 Muntaser Syed.
