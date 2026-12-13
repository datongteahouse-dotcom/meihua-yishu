"""梅花易数 Python 库。

起卦、互卦、变卦、体用生克。规则见 meihua.core 说明。
"""

from .core import (
    Reading,
    branch_number,
    cast_by_numbers,
    cast_by_time,
    changed_hexagram,
    element_relation,
    hexagram_from_lines,
    hexagram_from_trigrams,
    make_reading,
    moving_line_from_number,
    mutual_hexagram,
    trigram_from_number,
)
from .data import HEXAGRAMS, TRIGRAMS, Hexagram, Trigram

__version__ = "0.1.0"

__all__ = [
    "HEXAGRAMS", "TRIGRAMS", "Hexagram", "Reading", "Trigram",
    "branch_number", "cast_by_numbers", "cast_by_time",
    "changed_hexagram", "element_relation", "hexagram_from_lines",
    "hexagram_from_trigrams", "make_reading",
    "moving_line_from_number", "mutual_hexagram", "trigram_from_number",
]
