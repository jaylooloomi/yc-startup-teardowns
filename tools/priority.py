"""Explicit local preferences only. Never open a user's board implicitly."""
from personalize import personalize, requirements, validate


def prioritize(rows, candidates, profile, board):
    founder = (profile or {}).get("founder", {})
    validate(founder)
    if board is not None and (not isinstance(board, dict) or board.get("version") != 1
                              or not isinstance(board.get("items"), dict)):
        raise ValueError("Expected a board v1 export")
    history = board["items"] if board else {}
    peers = {}
    if founder:
        from coverage_yc import expanded
        peers = {r["slug"]: r for r in expanded()}
    keep = []
    for row in rows:
        item = candidates[row["idea_id"]]
        entry = history.get(item["title"], {})
        if not isinstance(entry, dict):
            raise ValueError("Invalid board record")
        if entry.get("state") == "rejected":
            continue
        rating = entry.get("rating", 0)
        if type(rating) is not int or not 0 <= rating <= 5:
            raise ValueError("Invalid board rating")
        if row["score"] is not None and (founder or rating):
            targets = requirements(item["seed"] + " " + item["title"], item["user"],
                                   [peers[k] for k in row["peers"] if k in peers])
            fit = personalize(row["score"], founder, targets)
            bonus = (rating - 3)*2 if rating else 0
            row.update(founder_fit=fit, rating_delta=bonus,
                       score=max(0, min(100, round(fit["priority"] + bonus, 2))))
        keep.append(row)
    if not keep:
        raise ValueError("All matching proposals were rejected on the supplied board")
    return sorted(keep, key=lambda r: (r["score"] is None, -(r["score"] or 0), r["title"]))


def gaps(row, research, item):
    missing = [dict(field=k, action="補查母題評分依據，保留來源日期") for k in row["missing"]]
    if not research["demand"]["direct_threads"]:
        missing.append(dict(field="direct_demand", action=item["interview"]))
    if not research["direct_alternatives"]:
        missing.append(dict(field="competitors", action="向三名使用者查核現用工具與切換成本"))
    missing.extend([dict(field="payment_intent", action="向五位預算決策者出示價格並記錄試點意願"),
                    dict(field="prototype", action=item["test"])])
    return missing
