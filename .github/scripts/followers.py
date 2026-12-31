"""Reads RunBud's own public follower counts and writes followers.json.

Usage: followers.py MAIN_JSON LIVE_JSON OUT_JSON
Starts from whichever file is newer, so a hand-made update on main always wins.
Instagram's number comes from its official API, through our own server (which holds the key).
If that's missing or old, its public page is tried, though Instagram often refuses GitHub's servers.
LinkedIn and X can't be read without signing in.
Those keep their last number, and "checked" says when each one was last really read.
"""
import datetime, json, re, sys, urllib.request

PAGES = {
    "instagram": ("https://www.instagram.com/myrunbud/", r'og:description" content="([\d,.]+[KM]?) Followers?'),
    "tiktok": ("https://www.tiktok.com/@myrunbud", r'"followerCount":(\d+)'),
    "facebook": ("https://www.facebook.com/people/Run-Bud/61597832638063/", r'og:description" content="Run Bud\. ([\d,.]+[KM]?) followers?'),
    "threads": ("https://www.threads.com/@myrunbud", r'og:description" content="([\d,.]+[KM]?) Followers?'),
}
OFFICIAL = "https://us-central1-runbud-26fe3.cloudfunctions.net/runBuddies"
FRESH_HOURS = 6


def official(get):
    """Counts read from a platform's own API: {"instagram": (count, when)}. Old ones are left out."""
    try:
        found = json.loads(get(OFFICIAL)).get("followers") or {}
    except Exception as e:
        print(f"official counts: not read ({type(e).__name__})")
        return {}
    now, out = datetime.datetime.now(datetime.timezone.utc), {}
    for net, v in found.items():
        try:
            count, at = v["count"], datetime.datetime.fromtimestamp(v["at"] / 1000, datetime.timezone.utc)
        except (KeyError, TypeError, ValueError, OverflowError, OSError):
            continue
        if net in PAGES and type(count) is int and count >= 0 and now - at < datetime.timedelta(hours=FRESH_HOURS):
            out[net] = (count, min(at, now).strftime("%Y-%m-%dT%H:%M:%SZ"))
    return out


def number(text):
    scale = {"K": 1_000, "M": 1_000_000}.get(text[-1], 1)
    return round(float(text.rstrip("KM").replace(",", "")) * scale)


def believable(net, new, old):
    # Instagram's public page can lag behind by days, so it may only raise the count.
    if net == "instagram" and new < old:
        return False
    # A sudden drop to under half is a broken page, not people leaving.
    return new * 2 >= old


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (compatible; follower-count/1.0)", "Accept-Language": "en-US,en"})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "replace")


def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def main(main_path, live_path, out_path, get=fetch):
    files = [d for d in (load(main_path), load(live_path)) if d]
    base = max(files, key=lambda d: d["updated"])
    counts, read = dict(base["counts"]), 0
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    checked = {n: base.get("checked", {}).get(n, base["updated"]) for n in counts}
    known = official(get)
    for net, (url, pattern) in PAGES.items():
        if net in known:
            counts[net], checked[net] = known[net]
            print(f"{net}: {counts[net]} (official)")
            read += 1
            continue
        try:
            found = re.search(pattern, get(url))
        except Exception as e:
            print(f"{net}: not read ({type(e).__name__})")
            continue
        if not found:
            print(f"{net}: no count on the page")
            continue
        new, old = number(found.group(1)), counts.get(net, 0)
        ok = believable(net, new, old)
        print(f"{net}: {new}" + ("" if ok else f" looks out of date, keeping {old}"))
        read += 1
        if ok:
            counts[net], checked[net] = new, now
    if not read:
        sys.exit("Nothing could be read, so the last counts stay up.")
    with open(out_path, "w") as f:
        json.dump({"updated": now, "checked": checked, "counts": counts}, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
