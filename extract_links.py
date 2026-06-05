import re
from pathlib import Path
# claude --resume 60deb1f1-27db-41d7-b64d-f3c7633fac02

def extract_tiktok_links(file_path: str = "vedio_link.txt") -> list[tuple[str, str]]:
    content = Path(file_path).read_text(encoding="utf-8")
    pattern = (
        r'href="(https://www\.tiktok\.com/@[^/]+/video/\d+)"'
        r'.*?<picture>.*?<img\s+alt="([^"]*)"'
    )
    return re.findall(pattern, content, re.DOTALL)


if __name__ == "__main__":
    results = extract_tiktok_links()
    with open("1.txt", "w", encoding="utf-8") as f:
        for link, alt in results:
            line = f"{link} {alt}"
            print(line)
            f.write(line + "\n")
    print(f"\n共提取 {len(results)} 个链接，已写入 1.txt")
