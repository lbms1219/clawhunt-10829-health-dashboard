#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成「健康指标看板」模拟数据集（30 天 × 40 位用户 = 1200 条日记录）。

全部为合成数据，不含任何真实个人健康信息。
用法:
    python3 scripts/build_dataset.py
"""

import argparse
import json
import random
from datetime import date, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "data" / "health_records.json"
OUT_TARGETS = BASE / "data" / "targets.json"

START = date(2026, 11, 15)
DAYS = 30
USERS = [f"U{i:02d}" for i in range(1, 41)]


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def build(seed: int = 20261115):
    rng = random.Random(seed)
    base = {u: {"steps": rng.randint(5200, 11000), "sleep": rng.uniform(6.2, 8.4),
               "hr": rng.randint(56, 74), "weight": rng.uniform(48, 88)} for u in USERS}
    records = []
    rid = 0
    for d in range(DAYS):
        day = START + timedelta(days=d)
        weekday = day.weekday()
        weekend_boost = 1.12 if weekday >= 5 else 1.0
        for u in USERS:
            rid += 1
            b = base[u]
            steps = int(b["steps"] * weekend_boost * rng.uniform(0.78, 1.22))
            sleep = round(clamp(b["sleep"] + rng.gauss(0, 0.45), 4.2, 10.2), 1)
            hr = int(clamp(b["hr"] + rng.gauss(0, 4.0), 48, 118))
            weight = round(clamp(b["weight"] + rng.gauss(0, 0.15) - d * 0.004, 44.0, 110.0), 1)
            water = int(clamp(rng.gauss(1650, 350), 700, 3200))
            active = int(clamp(steps / 110 + rng.gauss(0, 3), 5, 120))
            # 少量异常日：熬夜/生病/加班
            if rng.random() < 0.035:
                sleep = round(clamp(sleep - rng.uniform(1.5, 2.8), 3.0, 6.0), 1)
            if rng.random() < 0.02:
                hr = int(clamp(hr + rng.randint(18, 34), 80, 140))
            records.append({
                "id": f"H{rid:05d}",
                "user_id": u,
                "date": day.isoformat(),
                "weekday": ["周一", "周二", "周三", "周四", "周五", "周六", "周日"][weekday],
                "steps": steps,
                "sleep_hours": sleep,
                "resting_hr": hr,
                "weight_kg": weight,
                "water_ml": water,
                "active_minutes": active,
            })
    records.sort(key=lambda r: (r["date"], r["user_id"]))

    targets = {
        "steps": {"target": 8000, "unit": "步", "label": "每日步数", "op": ">="},
        "sleep_hours": {"target": 7.0, "unit": "小时", "label": "睡眠时长", "op": ">="},
        "resting_hr": {"target": 70, "unit": "bpm", "label": "静息心率", "op": "<="},
        "water_ml": {"target": 1500, "unit": "ml", "label": "饮水量", "op": ">="},
    }
    return {"meta": {"scenario": "健康管理 App「云步」30 天健康指标", "users": len(USERS),
                     "days": DAYS, "count": len(records), "generated": "synthetic"},
            "targets": targets, "records": records}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261115)
    args = ap.parse_args()
    data = build(args.seed)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_TARGETS.write_text(json.dumps(data["targets"], ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {OUT} ({len(data['records'])} records)")


if __name__ == "__main__":
    main()
