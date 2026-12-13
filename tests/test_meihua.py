import unittest

from meihua import (
    HEXAGRAMS,
    TRIGRAMS,
    branch_number,
    cast_by_numbers,
    cast_by_time,
    changed_hexagram,
    element_relation,
    hexagram_from_lines,
    moving_line_from_number,
    mutual_hexagram,
    trigram_from_number,
)
from meihua.data import HEXAGRAM_BY_ORDER


class TestData(unittest.TestCase):
    def test_eight_trigrams(self):
        self.assertEqual(len(TRIGRAMS), 8)
        self.assertEqual(TRIGRAMS[1].name, "乾")
        self.assertEqual(TRIGRAMS[8].name, "坤")
        self.assertEqual(TRIGRAMS[3].lines, (True, False, True))   # 离
        self.assertEqual(TRIGRAMS[6].lines, (False, True, False))  # 坎

    def test_sixty_four_hexagrams_unique(self):
        self.assertEqual(len(HEXAGRAMS), 64)
        self.assertEqual(len({h.lines for h in HEXAGRAMS}), 64)
        self.assertEqual([h.order for h in HEXAGRAMS], list(range(1, 65)))

    def test_known_hexagrams(self):
        tai = HEXAGRAM_BY_ORDER[11]
        self.assertEqual(tai.name, "地天泰")
        self.assertEqual(tai.lines, (True, True, True, False, False, False))
        self.assertEqual(HEXAGRAM_BY_ORDER[12].name, "天地否")
        self.assertEqual(HEXAGRAM_BY_ORDER[63].name, "水火既济")
        self.assertEqual(HEXAGRAM_BY_ORDER[64].name, "火水未济")
        self.assertIs(hexagram_from_lines(tai.lines), tai)


class TestCastingRules(unittest.TestCase):
    def test_trigram_from_number(self):
        self.assertEqual(trigram_from_number(1).name, "乾")
        self.assertEqual(trigram_from_number(8).name, "坤")   # 余零作八
        self.assertEqual(trigram_from_number(9).name, "乾")
        self.assertEqual(trigram_from_number(16).name, "坤")
        with self.assertRaises(ValueError):
            trigram_from_number(0)

    def test_moving_line_from_number(self):
        self.assertEqual(moving_line_from_number(1), 1)
        self.assertEqual(moving_line_from_number(6), 6)       # 余零作六
        self.assertEqual(moving_line_from_number(7), 1)
        self.assertEqual(moving_line_from_number(12), 6)

    def test_branch_number(self):
        self.assertEqual(branch_number("子"), 1)
        self.assertEqual(branch_number("午"), 7)
        self.assertEqual(branch_number("亥"), 12)
        with self.assertRaises(ValueError):
            branch_number("猫")


class TestReading(unittest.TestCase):
    def test_mutual_and_changed(self):
        qian = HEXAGRAM_BY_ORDER[1]                    # 乾为天
        self.assertEqual(mutual_hexagram(qian).name, "乾为天")
        self.assertEqual(changed_hexagram(qian, 1).name, "天风姤")
        tai = HEXAGRAM_BY_ORDER[11]                    # 地天泰
        self.assertEqual(mutual_hexagram(tai).name, "雷泽归妹")

    def test_cast_by_two_numbers(self):
        # 上乾(1) 下坤(8)，和 9，动爻 9%6=3
        reading = cast_by_numbers(1, 8)
        self.assertEqual(reading.original.name, "天地否")
        self.assertEqual(reading.moving_line, 3)
        # 动爻在下卦：下为用（坤土），上为体（乾金）；土生金，用生体
        self.assertEqual(reading.body.name, "乾")
        self.assertEqual(reading.use.name, "坤")
        self.assertEqual(reading.relation[0], "用生体")

    def test_cast_by_three_numbers(self):
        reading = cast_by_numbers(1, 1, 1)
        self.assertEqual(reading.original.name, "乾为天")
        self.assertEqual(reading.changed.name, "天风姤")
        self.assertEqual(reading.relation[0], "比和")

    def test_cast_by_time(self):
        # 子年正月初一子时：上卦 (1+1+1)%8=3 离，
        # 下卦 (1+1+1+1)%8=4 震，动爻 4%6=4
        reading = cast_by_time("子", 1, 1, "子")
        self.assertEqual(reading.original.name, "火雷噬嗑")
        self.assertEqual(reading.moving_line, 4)
        # 动爻在上卦：上为用（离火），下为体（震木）；木生火，体生用
        self.assertEqual(reading.body.name, "震")
        self.assertEqual(reading.use.name, "离")
        self.assertEqual(reading.relation[0], "体生用")

    def test_cast_by_time_numeric_branches(self):
        self.assertEqual(
            cast_by_time(1, 1, 1, 1).original.name,
            cast_by_time("子", 1, 1, "子").original.name)


class TestElementRelation(unittest.TestCase):
    def test_all_five_relations(self):
        self.assertEqual(element_relation("金", "金")[0], "比和")
        self.assertEqual(element_relation("金", "土")[0], "用生体")
        self.assertEqual(element_relation("木", "火")[0], "体生用")
        self.assertEqual(element_relation("木", "金")[0], "用克体")
        self.assertEqual(element_relation("金", "木")[0], "体克用")
        with self.assertRaises(ValueError):
            element_relation("金", "风")


if __name__ == "__main__":
    unittest.main()
