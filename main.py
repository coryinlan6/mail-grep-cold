import sys
def main() -> int:
    lines = [l.strip() for l in sys.stdin if l.strip()]
    kept = [l for l in lines if not l.startswith("#") and len(l) <= 110]
    print(f"cron_schedules: {len(kept)}/{len(lines)}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())