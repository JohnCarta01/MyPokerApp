from .report_parser import parse_file

# This explicitly defines what gets imported when someone uses "from parser import *"
__all__ = ["parse_file"]