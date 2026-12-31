"""algorithm 레포가 만든 problems.json을 읽어서 프로필 README의 알고리즘 구역을 갱신한다.
문제 분석은 algorithm 레포의 scripts/build_index.py가 맡고, 여기서는 한 줄 요약만 만든다.

대문은 포트폴리오용이라 문제 목록 대신 "총 몇 문제, 사이트별 개수, 전체 목록 링크"만 보여 준다.
요약 내용이 바뀌지 않으면 README를 건드리지 않는다.

사용법: python scripts/update_readme.py <problems.json 경로> <README 경로>
"""
import json
import re
import sys
from pathlib import Path

START = "<!-- SOLVED:START -->"
END = "<!-- SOLVED:END -->"
TITLE = "### 🧩 Algorithm"
LIST_URL = "https://github.com/Hiri-kor/algorithm"


def build_section(problems):
    """제목과 한 줄 요약."""
    if not problems:
        return f"{TITLE}\n아직 기록된 문제가 없습니다."

    # 사이트별 개수: {"SWEA": 3, "프로그래머스": 1}
    counts = {}
    for p in problems:
        counts[p["site"]] = counts.get(p["site"], 0) + 1
    by_site = " · ".join(f"{site} {counts[site]}" for site in sorted(counts))

    return (
        f"{TITLE}\n"
        f"백준 · SWEA · 프로그래머스 풀이를 Python으로 기록하고 있습니다. "
        f"**총 {len(problems)}문제** ({by_site}) · [전체 목록]({LIST_URL})"
    )


def get_section(readme_text):
    """START와 END 주석 사이의 내용을 꺼낸다."""
    if START not in readme_text or END not in readme_text:
        raise SystemExit(f"README에 {START} / {END} 표시가 없습니다.")
    m = re.search(re.escape(START) + r"\n?(.*?)\n?" + re.escape(END), readme_text, re.S)
    return m.group(1)


def replace_section(readme_text, new_content):
    """START와 END 주석 사이의 내용만 새 내용으로 바꾼다."""
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    return pattern.sub(lambda _: f"{START}\n{new_content}\n{END}", readme_text)


def main():
    if len(sys.argv) != 3:
        raise SystemExit("사용법: python update_readme.py <problems.json 경로> <README 경로>")
    json_path = Path(sys.argv[1])
    readme_path = Path(sys.argv[2])

    problems = json.loads(json_path.read_text(encoding="utf-8"))
    old = readme_path.read_text(encoding="utf-8")
    section = build_section(problems)

    if get_section(old) == section:
        print("변경 없음")
        return

    readme_path.write_text(replace_section(old, section), encoding="utf-8")
    print(f"README 갱신: 총 {len(problems)}문제")


if __name__ == "__main__":
    main()
