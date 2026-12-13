"""梅花易数起卦与体用分析。

规则照《梅花易数》通行说法：
- 八卦取数除八，余零作八；动爻除六，余零作六。
- 时间起卦：上卦 = 年支数 + 农历月 + 农历日；
  下卦 = 上式再加时支数；动爻 = 下卦总数。
  年支、时支按子一、丑二……亥十二。
- 动爻所在之卦为用卦，另一卦为体卦。
- 互卦取本卦二三四爻为下互、三四五爻为上互；
  变卦将动爻阴阳互换。
"""

from dataclasses import dataclass

from .data import (
    HEXAGRAM_BY_LINES,
    HEXAGRAM_BY_PAIR,
    TRIGRAM_BY_LINES,
    TRIGRAMS,
    Hexagram,
    Trigram,
)

EARTHLY_BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

# 五行相生、相克
GENERATES = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
CONTROLS = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}


def branch_number(branch):
    """地支转数：子 1、丑 2、……、亥 12。"""
    if branch not in EARTHLY_BRANCHES:
        raise ValueError("不是地支: %r" % (branch,))
    return EARTHLY_BRANCHES.index(branch) + 1


def trigram_from_number(number):
    """任意正整数除八取余定卦，余零作坤八。"""
    if not isinstance(number, int) or number <= 0:
        raise ValueError("起卦数须为正整数: %r" % (number,))
    return TRIGRAMS[number % 8 or 8]


def moving_line_from_number(number):
    """任意正整数除六取余定动爻，余零作六爻。返回 1-6，自下而上。"""
    if not isinstance(number, int) or number <= 0:
        raise ValueError("起卦数须为正整数: %r" % (number,))
    return number % 6 or 6


def hexagram_from_trigrams(upper, lower):
    return HEXAGRAM_BY_PAIR[(upper.number, lower.number)]


def hexagram_from_lines(lines):
    lines = tuple(bool(x) for x in lines)
    if len(lines) != 6:
        raise ValueError("须六爻: %r" % (lines,))
    return HEXAGRAM_BY_LINES[lines]


def mutual_hexagram(hexagram):
    """互卦：二三四爻为下互，三四五爻为上互。"""
    lines = hexagram.lines
    lower = TRIGRAM_BY_LINES[lines[1:4]]
    upper = TRIGRAM_BY_LINES[lines[2:5]]
    return hexagram_from_trigrams(upper, lower)


def changed_hexagram(hexagram, moving_line):
    """变卦：动爻阴阳互换。moving_line 1-6，自下而上。"""
    if moving_line not in range(1, 7):
        raise ValueError("动爻须在 1-6: %r" % (moving_line,))
    lines = list(hexagram.lines)
    lines[moving_line - 1] = not lines[moving_line - 1]
    return hexagram_from_lines(lines)


def element_relation(body_element, use_element):
    """体用五行关系，返回 (关系名, 传统断语)。

    断语只录传统说法，不作吉凶保证。
    """
    for element in (body_element, use_element):
        if element not in GENERATES:
            raise ValueError("不是五行: %r" % (element,))
    if body_element == use_element:
        return "比和", "体用比和，传统断为吉"
    if GENERATES[use_element] == body_element:
        return "用生体", "用生体，传统断为吉"
    if GENERATES[body_element] == use_element:
        return "体生用", "体生用，主耗泄，传统断为不利"
    if CONTROLS[use_element] == body_element:
        return "用克体", "用克体，传统断为凶"
    return "体克用", "体克用，传统断为小吉，费力可成"


@dataclass(frozen=True)
class Reading:
    original: Hexagram      # 本卦
    mutual: Hexagram        # 互卦
    changed: Hexagram       # 变卦
    moving_line: int        # 动爻 1-6
    body: Trigram           # 体卦
    use: Trigram            # 用卦

    @property
    def relation(self):
        return element_relation(self.body.element, self.use.element)

    def summary(self):
        relation, note = self.relation
        return "\n".join([
            "本卦 %s %s（第%d卦），%d爻动" % (
                self.original.symbol, self.original.name,
                self.original.order, self.moving_line),
            "互卦 %s %s（第%d卦）" % (
                self.mutual.symbol, self.mutual.name, self.mutual.order),
            "变卦 %s %s（第%d卦）" % (
                self.changed.symbol, self.changed.name, self.changed.order),
            "体卦 %s%s（%s），用卦 %s%s（%s）" % (
                self.body.symbol, self.body.name, self.body.element,
                self.use.symbol, self.use.name, self.use.element),
            "体用关系：%s。%s。" % (relation, note),
        ])


def make_reading(upper, lower, moving_line):
    original = hexagram_from_trigrams(upper, lower)
    if moving_line not in range(1, 7):
        raise ValueError("动爻须在 1-6: %r" % (moving_line,))
    # 动爻在下卦（1-3）则下为用、上为体；在上卦（4-6）则反之
    if moving_line <= 3:
        body, use = upper, lower
    else:
        body, use = lower, upper
    return Reading(
        original=original,
        mutual=mutual_hexagram(original),
        changed=changed_hexagram(original, moving_line),
        moving_line=moving_line,
        body=body,
        use=use,
    )


def cast_by_numbers(upper_number, lower_number, moving_number=None):
    """数字起卦。

    两数：第一数定上卦，第二数定下卦，两数之和定动爻。
    三数：第三数单独定动爻。
    """
    upper = trigram_from_number(upper_number)
    lower = trigram_from_number(lower_number)
    if moving_number is None:
        moving_number = upper_number + lower_number
    return make_reading(upper, lower, moving_line_from_number(moving_number))


def cast_by_time(year_branch, lunar_month, lunar_day, hour_branch):
    """时间起卦。

    year_branch、hour_branch 可传地支字（「子」）或数（1-12）；
    lunar_month、lunar_day 为农历月、日。本库不做公农历换算，
    调用方须先换好农历。
    """
    year = branch_number(year_branch) if isinstance(year_branch, str) else year_branch
    hour = branch_number(hour_branch) if isinstance(hour_branch, str) else hour_branch
    for value in (year, lunar_month, lunar_day, hour):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("时间起卦各数须为正整数: %r" % (value,))
    upper_total = year + lunar_month + lunar_day
    lower_total = upper_total + hour
    return make_reading(
        trigram_from_number(upper_total),
        trigram_from_number(lower_total),
        moving_line_from_number(lower_total),
    )
