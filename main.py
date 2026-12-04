"""Wallet horoscope entry for make.fun.

Writes the horoscope to /output/entry.txt for the judge.
"""
import os

# 19 words, 111 characters: next week's horoscope for a crypto wallet.
LINE = "Mercury enters your portfolio: expect sudden gains, faster losses, and a chart you will check at 3 a.m. anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
