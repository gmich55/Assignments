import os

LF = "server.log"
LEVELS = ["INFO", "WARNING", "ERROR"]
SEP = "=" * 15


def get_log():
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, LF)

def rl(path):
    cnt = {lvl: 0 for lvl in LEVELS}
    eph = {}
    with open(path, "r") as f:
        for line in f:
            p = line.split()

            if len(p) >= 3:
                hr = p[1][:2]
                lvl = p[2]

                if lvl in cnt:
                    cnt[lvl] += 1

                if lvl == "ERROR":
                    eph[hr] = eph.get(hr, 0) + 1

    return cnt, eph

def pr(cnt, eph):
    print("LOG FILE REPORT")
    print(SEP)
    for lvl in LEVELS:
        print(f"{lvl + ':':<10}{cnt[lvl]}")
    print(SEP)
    print("Errors Per Hour:")
    for hr in sorted(eph):
        print(f"{hr:<6}{eph[hr]}")

def main():
    cnt, eph = rl(get_log())
    pr(cnt, eph)

if __name__ == "__main__":
    main()