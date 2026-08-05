"""qrez: high-rate screen-to-camera data transfer via streaming visual codes.

qrez encodes data into a temporal stream of visual codes displayed on a
screen and decodes it from camera capture. The research program behind it
targets layered colour multiplexing, learned demixing, rateless transport,
and raw sensor (CFA) decoding. See research/landscape.md in the repository
for the full literature landscape and design rationale.

This is a pre-alpha scaffold. The public API is not yet stable.
"""

__version__ = "0.1.0"

__all__ = ["__version__"]
