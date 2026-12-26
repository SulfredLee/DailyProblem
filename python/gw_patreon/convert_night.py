import argparse
import logging
import re
from pathlib import Path
from typing import Any, Optional


if __package__:
    from .base_name_converter import BaseNameConverter
else:
    from base_name_converter import BaseNameConverter


class NightNameConverter(BaseNameConverter):
    PATTERN = re.compile(
        r"(?P<year>\d{4})_(?P<month>\d{1,2})_(?P<day>\d{1,2})\s+"
        r".*神秘之夜》：\s*"
        r"(?P<title>.+)\.(?P<extension>m4a)",
        re.IGNORECASE,
    )
    MP3_PATTERN = re.compile(
        r"《異靈異異[．·]神秘之夜》\s*"
        r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})\s*\\?_\s*"
        r"(?P<title>.+?)(?:\s+\\?_\s+.*?)?"
        r"\s+mp3聲音檔案?(?:\s+\(全一節\))?\.(?P<extension>mp3)",
        re.IGNORECASE,
    )

    def convert_name(self, name: str) -> Optional[str]:
        match = self.PATTERN.fullmatch(name) or self.MP3_PATTERN.fullmatch(name)
        if not match:
            return None

        year = match["year"]
        month = int(match["month"])
        day = int(match["day"])
        # get title with first 10 char or until , . ?
        title = re.split(r"[，。？]", match["title"].strip(), maxsplit=1)[0][:10]
        extension = match["extension"].lower()
        return f"{year}{month:02d}{day:02d} 神秘之夜 {title}.{extension}"


def get_args() -> Any:
    parser = argparse.ArgumentParser(
        description="Rename 異靈異異·神秘之夜 M4A and MP3 files."
    )
    parser.add_argument("folder", type=Path, help="Folder containing M4A or MP3 files")
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Preview changes without renaming files",
    )
    parser.add_argument(
        "--recursive", action="store_true",
        help="Also scan subfolders",
    )

    return parser.parse_args()

def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
    )
    args = get_args()
    converter = NightNameConverter()

    converter.run(args.folder, dry_run=args.dry_run, recursive=args.recursive)


if __name__ == "__main__":
    main()
