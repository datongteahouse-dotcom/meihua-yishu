# meihua-yishu

梅花易数 Python 库。八卦、六十四卦、时间起卦、数字起卦、
本卦互卦变卦、体用五行生克。

Meihua Yishu (Plum Blossom Numerology) divination library in Python:
trigrams, the 64 hexagrams, casting by time or by numbers,
mutual and changed hexagrams, and body/use five-element analysis.

## 安装

```bash
pip install .
```

无第三方依赖，Python 3.8 以上。

## 用法

```python
from meihua import cast_by_numbers, cast_by_time

# 数字起卦：两数定上下卦、和定动爻；也可传三数，第三数定动爻
reading = cast_by_numbers(3, 5)
print(reading.summary())

# 时间起卦：年支、农历月、农历日、时支
# 本库不做公农历换算，月日须先换成农历
reading = cast_by_time("辰", 3, 15, "午")
print(reading.original.name, reading.mutual.name, reading.changed.name)
print(reading.body.name, reading.use.name, reading.relation)
```

命令行：

```bash
python -m meihua numbers 3 5
python -m meihua time 辰 3 15 午
```

## 起卦规则

- 先天八卦数：乾一、兑二、离三、震四、巽五、坎六、艮七、坤八。
  取数除八，余零作八；动爻除六，余零作六。
- 时间起卦：上卦 = 年支数 + 农历月 + 农历日；
  下卦 = 上式再加时支数；动爻 = 下卦总数。
  地支数按子一、丑二……亥十二。
- 互卦取本卦二三四爻为下互、三四五爻为上互；
  变卦将动爻阴阳互换。
- 动爻所在之卦为用卦，另一卦为体卦。
  体用关系分比和、用生体、体生用、用克体、体克用五种。

## 测试

```bash
python -m unittest discover -s tests
```

## 说明

本库只做起卦与卦象计算，断语录传统说法，供研究与学习。
