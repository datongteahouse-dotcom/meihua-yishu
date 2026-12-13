"""八卦与六十四卦数据。

先天八卦数：乾一、兑二、离三、震四、巽五、坎六、艮七、坤八。
爻序一律自下而上，True 为阳爻，False 为阴爻。
六十四卦按通行本卦序排列。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Trigram:
    number: int          # 先天数 1-8
    name: str            # 卦名
    symbol: str          # Unicode 卦象
    lines: tuple         # 三爻，自下而上
    element: str         # 五行
    nature: str          # 自然取象
    family: str          # 家人取象


TRIGRAMS = {
    1: Trigram(1, "乾", "\u2630", (True, True, True), "金", "天", "父"),
    2: Trigram(2, "兑", "\u2631", (True, True, False), "金", "泽", "少女"),
    3: Trigram(3, "离", "\u2632", (True, False, True), "火", "火", "中女"),
    4: Trigram(4, "震", "\u2633", (True, False, False), "木", "雷", "长男"),
    5: Trigram(5, "巽", "\u2634", (False, True, True), "木", "风", "长女"),
    6: Trigram(6, "坎", "\u2635", (False, True, False), "水", "水", "中男"),
    7: Trigram(7, "艮", "\u2636", (False, False, True), "土", "山", "少男"),
    8: Trigram(8, "坤", "\u2637", (False, False, False), "土", "地", "母"),
}

TRIGRAM_BY_LINES = {t.lines: t for t in TRIGRAMS.values()}
TRIGRAM_BY_NAME = {t.name: t for t in TRIGRAMS.values()}


@dataclass(frozen=True)
class Hexagram:
    order: int           # 通行本卦序 1-64
    name: str            # 卦名，如「地天泰」
    short_name: str      # 单字卦名，如「泰」
    upper: Trigram       # 上卦
    lower: Trigram       # 下卦

    @property
    def lines(self):
        """六爻，自下而上。"""
        return self.lower.lines + self.upper.lines

    @property
    def symbol(self):
        return chr(0x4DC0 + self.order - 1)


# (卦序, 全名, 单字名, 上卦先天数, 下卦先天数)
_HEXAGRAM_TABLE = [
    (1, "乾为天", "乾", 1, 1), (2, "坤为地", "坤", 8, 8),
    (3, "水雷屯", "屯", 6, 4), (4, "山水蒙", "蒙", 7, 6),
    (5, "水天需", "需", 6, 1), (6, "天水讼", "讼", 1, 6),
    (7, "地水师", "师", 8, 6), (8, "水地比", "比", 6, 8),
    (9, "风天小畜", "小畜", 5, 1), (10, "天泽履", "履", 1, 2),
    (11, "地天泰", "泰", 8, 1), (12, "天地否", "否", 1, 8),
    (13, "天火同人", "同人", 1, 3), (14, "火天大有", "大有", 3, 1),
    (15, "地山谦", "谦", 8, 7), (16, "雷地豫", "豫", 4, 8),
    (17, "泽雷随", "随", 2, 4), (18, "山风蛊", "蛊", 7, 5),
    (19, "地泽临", "临", 8, 2), (20, "风地观", "观", 5, 8),
    (21, "火雷噬嗑", "噬嗑", 3, 4), (22, "山火贲", "贲", 7, 3),
    (23, "山地剥", "剥", 7, 8), (24, "地雷复", "复", 8, 4),
    (25, "天雷无妄", "无妄", 1, 4), (26, "山天大畜", "大畜", 7, 1),
    (27, "山雷颐", "颐", 7, 4), (28, "泽风大过", "大过", 2, 5),
    (29, "坎为水", "坎", 6, 6), (30, "离为火", "离", 3, 3),
    (31, "泽山咸", "咸", 2, 7), (32, "雷风恒", "恒", 4, 5),
    (33, "天山遁", "遁", 1, 7), (34, "雷天大壮", "大壮", 4, 1),
    (35, "火地晋", "晋", 3, 8), (36, "地火明夷", "明夷", 8, 3),
    (37, "风火家人", "家人", 5, 3), (38, "火泽睽", "睽", 3, 2),
    (39, "水山蹇", "蹇", 6, 7), (40, "雷水解", "解", 4, 6),
    (41, "山泽损", "损", 7, 2), (42, "风雷益", "益", 5, 4),
    (43, "泽天夬", "夬", 2, 1), (44, "天风姤", "姤", 1, 5),
    (45, "泽地萃", "萃", 2, 8), (46, "地风升", "升", 8, 5),
    (47, "泽水困", "困", 2, 6), (48, "水风井", "井", 6, 5),
    (49, "泽火革", "革", 2, 3), (50, "火风鼎", "鼎", 3, 5),
    (51, "震为雷", "震", 4, 4), (52, "艮为山", "艮", 7, 7),
    (53, "风山渐", "渐", 5, 7), (54, "雷泽归妹", "归妹", 4, 2),
    (55, "雷火丰", "丰", 4, 3), (56, "火山旅", "旅", 3, 7),
    (57, "巽为风", "巽", 5, 5), (58, "兑为泽", "兑", 2, 2),
    (59, "风水涣", "涣", 5, 6), (60, "水泽节", "节", 6, 2),
    (61, "风泽中孚", "中孚", 5, 2), (62, "雷山小过", "小过", 4, 7),
    (63, "水火既济", "既济", 6, 3), (64, "火水未济", "未济", 3, 6),
]

HEXAGRAMS = tuple(
    Hexagram(order, name, short, TRIGRAMS[upper], TRIGRAMS[lower])
    for order, name, short, upper, lower in _HEXAGRAM_TABLE
)

HEXAGRAM_BY_PAIR = {(h.upper.number, h.lower.number): h for h in HEXAGRAMS}
HEXAGRAM_BY_LINES = {h.lines: h for h in HEXAGRAMS}
HEXAGRAM_BY_ORDER = {h.order: h for h in HEXAGRAMS}
