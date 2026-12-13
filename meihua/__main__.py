"""命令行起卦。

    python -m meihua numbers 3 5        两数起卦
    python -m meihua numbers 3 5 2      三数起卦
    python -m meihua time 辰 3 15 午    时间起卦（农历月日）
"""

import argparse
import sys

from .core import cast_by_numbers, cast_by_time


def main(argv=None):
    parser = argparse.ArgumentParser(prog="meihua", description="梅花易数起卦")
    sub = parser.add_subparsers(dest="command", required=True)

    p_numbers = sub.add_parser("numbers", help="数字起卦")
    p_numbers.add_argument("numbers", nargs="+", type=int,
                           help="两个或三个正整数")

    p_time = sub.add_parser("time", help="时间起卦")
    p_time.add_argument("year_branch", help="年支，如 辰")
    p_time.add_argument("lunar_month", type=int, help="农历月")
    p_time.add_argument("lunar_day", type=int, help="农历日")
    p_time.add_argument("hour_branch", help="时支，如 午")

    args = parser.parse_args(argv)
    try:
        if args.command == "numbers":
            if len(args.numbers) not in (2, 3):
                parser.error("数字起卦须两个或三个数")
            reading = cast_by_numbers(*args.numbers)
        else:
            reading = cast_by_time(
                args.year_branch, args.lunar_month,
                args.lunar_day, args.hour_branch)
    except ValueError as exc:
        print("错误：%s" % exc, file=sys.stderr)
        return 1
    print(reading.summary())
    return 0


if __name__ == "__main__":
    sys.exit(main())
