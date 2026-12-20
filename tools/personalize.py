"""Optional founder signals. Empty lists do not influence the score."""
from collections import Counter

FIELDS = ("skills", "contacts", "interests", "industries")
SKILLS = ("audio", "vision", "data", "text", "automation")


def requirements(title, user, peers):
    if any(w in title for w in ("語音", "電話", "影音", "口說", "音訊")):
        skill = "audio"
    elif any(w in title for w in ("圖說", "圖片", "PDF")):
        skill = "vision"
    elif any(w in title for w in ("核對", "比對", "財務", "帳", "異常", "分析", "庫存", "資料", "統計", "試算")):
        skill = "data"
    elif any(w in title for w in ("排程", "追蹤", "提醒", "分流", "監測", "預警")):
        skill = "automation"
    else:
        skill = "text"
    sectors = Counter(r["industry"] for r in peers if r["industry"] not in (None, "unknown", "horizontal"))
    return dict(skills=[skill], contacts=[user], interests=[title],
                industries=[k for k, _ in sectors.most_common(2)])


def validate(founder):
    if not isinstance(founder, dict) or set(founder) - set(FIELDS):
        raise ValueError("expected founder skills, contacts, interests or industries")
    for field, terms in founder.items():
        if not isinstance(terms, list) or any(not isinstance(t, str) or not t.strip() for t in terms):
            raise ValueError(f"expected non-empty strings in {field}")
    if set(founder.get("skills", [])) - set(SKILLS):
        raise ValueError(f"skills must use {SKILLS}")


def personalize(base, founder, targets):
    signals = {}
    for field in FIELDS:
        terms = founder.get(field)
        if not terms or not targets[field]:
            continue
        signals[field] = [t for t in terms if any(t.casefold() in v.casefold() if field in ("contacts", "interests")
                                                 else t == v for v in targets[field])]
    weight = 0.075 * len(signals)
    total = round(base * (1 - weight) + 7.5 * sum(map(bool, signals.values())), 2)
    return dict(priority=total, original=base, delta=round(total - base, 2),
                matched=signals, targets=targets)
