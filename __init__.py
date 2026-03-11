"""Top-level package for comfynodehsm."""

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]

__author__ = """ComfyHsm"""
__email__ = "hongshuman@outlook.com"
__version__ = "0.0.1"

from .src.comfynodehsm.nodes import NODE_CLASS_MAPPINGS
from .src.comfynodehsm.nodes import NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./web"
