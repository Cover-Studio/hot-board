#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把 topics.txt / filter.txt 编译成 dict.json，供网页直连模式在浏览器里打分用。
改了词表之后跑一次：  python build_dict.py
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def lines(name):
    p = os.path.join(BASE, name)
    out = []
    if not os.path.exists(p):
        return out
    with open(p, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                out.append(line)
    return out


def main():
    topics = []
    for line in lines("topics.txt"):
        if "|" in line:
            w, wt = line.rsplit("|", 1)
            try:
                topics.append([w.strip(), int(wt)])
            except ValueError:
                topics.append([w.strip(), 1])
        else:
            topics.append([line, 1])
    topics.sort(key=lambda x: -len(x[0]))

    data = {"topics": topics, "filter": lines("filter.txt")}
    p = os.path.join(BASE, "dict.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print("dict.json 已更新：%d 个选题词，%d 个红线词" % (len(topics), len(data["filter"])))


if __name__ == "__main__":
    main()
