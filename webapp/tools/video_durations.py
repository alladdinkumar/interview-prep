"""Record the real running time of every video in the plan.

Reads the video IDs in plan/topic-videos.md and plan/problem-videos.md, asks YouTube's
player endpoint for each one's length, and writes plan/video-durations.json
({video_id: seconds}). The planner uses these to estimate how long each item takes.

    python webapp/tools/video_durations.py           # only IDs not yet recorded
    python webapp/tools/video_durations.py --all     # re-check every ID
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "webapp"))
import topics as T  # noqa: E402
import yt  # noqa: E402

OUT = ROOT / "plan" / "video-durations.json"


def main():
    known = {} if "--all" in sys.argv or not OUT.exists() else json.loads(OUT.read_text(encoding="utf-8"))
    ids = []
    for table in (T.load_topic_videos(), T.load_problem_videos()):
        for vids in table.values():
            for v in vids:
                if v["id"] not in known and v["id"] not in ids:
                    ids.append(v["id"])
    print(f"{len(known)} recorded, {len(ids)} to fetch")

    def one(vid):
        d = yt.details(vid)
        return vid, (d or {}).get("seconds", 0)

    missing = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        for i, (vid, secs) in enumerate(pool.map(one, ids), 1):
            if secs:
                known[vid] = secs
            else:
                missing.append(vid)
            if i % 100 == 0:
                print(f"  {i}/{len(ids)}")
    OUT.write_text(json.dumps(dict(sorted(known.items())), indent=0) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {len(known)} durations; {len(missing)} without a length: {missing[:20]}")


if __name__ == "__main__":
    main()
